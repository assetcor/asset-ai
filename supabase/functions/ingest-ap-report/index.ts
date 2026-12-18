import { createClient } from 'https://esm.sh/@supabase/supabase-js@2.49.1'

const json = (status: number, body: Record<string, unknown>) =>
  new Response(JSON.stringify(body), {
    status,
    headers: { 'Content-Type': 'application/json' },
  })

const bytesEqual = (left: string, right: string) => {
  const a = new TextEncoder().encode(left)
  const b = new TextEncoder().encode(right)
  if (a.length === 0 || a.length !== b.length) return false
  let diff = 0
  for (let i = 0; i < a.length; i += 1) diff |= a[i] ^ b[i]
  return diff === 0
}

const admitPlaySnapshot = (
  payload: Record<string, unknown>,
  sentAt: string,
  renderText: string,
): { error: string; cause: string } | null => {
  const figures = (payload.figures || {}) as Record<string, unknown>
  const windows = payload.cohort_window_trades
  const trades = Number(figures.market_trades)
  if (!Array.isArray(windows) || !Number.isFinite(trades)) {
    return { error: 'PRECONDITION_FAILED', cause: 'T8 : fenêtres ou total absents' }
  }
  const total = windows.reduce((sum, item) => sum + Number(item), 0)
  if (total !== trades) {
    return { error: 'PRECONDITION_FAILED', cause: 'T8 : somme des fenêtres différente du total' }
  }
  const taken = Date.parse(String(payload.copy_finished_at || ''))
  const sent = Date.parse(sentAt)
  if (!Number.isFinite(taken) || !Number.isFinite(sent) || taken >= sent) {
    return { error: 'PRECONDITION_FAILED', cause: "T12 : copie postérieure à l'envoi" }
  }
  if (!renderText.includes(String(trades))) {
    return { error: 'PRECONDITION_FAILED', cause: 'CK-09 / T11 : le texte ne reprend pas le total du JSON' }
  }
  return null
}

Deno.serve(async (req) => {
  if (req.method !== 'POST') return json(405, { error: 'method_not_allowed' })
  const expected = Deno.env.get('ASSET_IA_INGEST_SECRET') || ''
  const provided = req.headers.get('x-asset-ia-ingest-secret') || ''
  if (!bytesEqual(expected, provided)) return json(401, { error: 'unauthorized' })

  const supabaseUrl = Deno.env.get('SUPABASE_URL') || ''
  const serviceRoleKey = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY') || ''
  if (!supabaseUrl || !serviceRoleKey) return json(500, { error: 'missing_supabase_env' })

  const body = await req.json().catch(() => null)
  if (!body || typeof body !== 'object') return json(400, { error: 'INPUT_INVALID' })
  const snapshot = body.snapshot
  const counts = body.archive_counts
  if (!snapshot || !counts) return json(400, { error: 'PRECONDITION_FAILED payload incomplet' })
  const payload = { ...snapshot, archive_counts: counts }
  const serialized = JSON.stringify(payload)
  if (/(subject_id|profile_id|subject_map)/i.test(serialized)) {
    return json(400, { error: 'INPUT_INVALID données de joueurs refusées' })
  }

  const admitted = admitPlaySnapshot(
    payload,
    String(body.sent_at || ''),
    String(body.render?.content || body.render_text || ''),
  )
  if (admitted) return json(400, admitted)
  if (body.mode === 'admit') return json(200, { ok: true })

  const admin = createClient(supabaseUrl, serviceRoleKey, {
    auth: { persistSession: false, autoRefreshToken: false },
  })
  const deposited = await admin.rpc('ap_deposit_intake', {
    p_payload: payload,
    p_kind: body.kind === 'publie' ? 'publie' : 'essai',
    p_source: body.source === 'sunday_send' ? 'sunday_send' : 'analytics_go',
    p_render_format: body.render?.format || 'html',
    p_render_content: body.render?.content || null,
  })
  if (deposited.error) return json(500, { error: 'PRECONDITION_FAILED dépôt refusé' })
  return json(200, deposited.data)
})
