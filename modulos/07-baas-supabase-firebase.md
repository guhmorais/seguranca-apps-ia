# 07 — BaaS: Supabase (RLS) e Firebase (Rules)

O erro mais caro do vibe coding: banco aberto porque a regra de acesso ficou
desligada ou permissiva demais. A anon key é pública por design — quem protege
é a regra no banco.

## Supabase — o que procurar
- Tabela sem Row Level Security ativado.
- Política permissiva: `USING (true)` em SELECT/UPDATE/DELETE para `anon`/`authenticated`.
- Service role key no front-end (ela ignora RLS: é chave de deus).
- Storage bucket público com arquivo privado; função RPC sem checagem de dono.

## Supabase — correção
- RLS **ativado em todas as tabelas**, políticas por dono
  (`auth.uid() = user_id`) para SELECT/INSERT/UPDATE/DELETE.
- Testar com a anon key, deslogado e como outro usuário: não pode listar
  usuários nem dado alheio.
- Service role só no servidor.

## Firebase — o que procurar
- Firestore/Realtime Rules abertas: `allow read, write: if true;`
- Regra que só exige login (`request.auth != null`) sem conferir dono do documento.
- Storage rules públicas; Cloud Functions sem checagem de auth/papel.

## Firebase — correção
- Rules por dono (`request.auth.uid == resource.data.userId`), negar por padrão,
  validar campos na escrita (impedir `role: 'admin'` vindo do cliente).
- Testar no Rules Playground / emulador com usuário A tentando dado do B.
