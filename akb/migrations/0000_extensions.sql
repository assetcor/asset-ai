-- Extensions du projet dédié Asset IA.
-- pgvector sert à l'indexation sémantique (module 4, section 6).
-- Le schéma extensions est celui qu'utilise Supabase.

create schema if not exists extensions;

create extension if not exists vector with schema extensions;
