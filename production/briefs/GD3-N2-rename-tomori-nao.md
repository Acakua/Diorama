# GD3-N2: the witch is now Tomori, the cat is now Nao

## Objective
The user's decision (2026-12-01): rename the witch **Linh → Tomori** and the cat **Mun → Nao**, everywhere the player
can read them. The JavaScript identifiers stay as they are (the `Mun` object, `__dao.mun`, `AG`), because tools and
tests use them.

## Read first
`AGENTS.md`.

## Files you may change
`dao-coi-nuoc.html` only.

## Spec
1. **Every player-facing text.** Replace the whole word `Linh` with `Tomori` and the whole word `Mun` with `Nao`.
   - **Where.** This covers:
     - string literals, template literals and HTML text, including the journal lines (`logJ`), notes (`note`), the
       ledger, the HUD and the help text;
     - the attributes `aria-label`, `title`, `alt` and the `<title>`.
   - **Whole word only.** Do not touch longer words that contain these letters. Today there are 104 whole-word
     `Linh` and 95 whole-word `Mun` in the file.
   - **Count the code uses first.** Before you change anything, count the code uses of `Mun`. These are the
     identifier `Mun` followed by `.`, `=`, `(`, `!`, `,`, `)`, or used in `typeof Mun`, `const Mun`, `mun:Mun` and
     similar. **Leave them unchanged.** Change only the word when it is inside a string, a template literal, HTML text,
     an attribute value or a comment.
   - **Comments.** Update the code comments that say Linh or Mun as well.
2. **Old saves (journal).** In `loadW`, after the journal is loaded, replace the same whole words in each saved
   journal entry's text, so an old island reads with the new names.
   - Grep `loadW` and find where the journal array is validated.
   - Use a word-boundary regex that understands Vietnamese letters: `/(?<![\p{L}\p{N}_])Linh(?![\p{L}\p{N}_])/gu`, and
     the same pattern for Mun.
3. **Grammar.** Check each changed sentence still reads naturally in Vietnamese. "cô" stays the pronoun for Tomori,
   and "Nao" is used like "Mun" was (e.g. "Sổ của Nao").
4. **The VRM.** Do not change the VRM model files, its meta, or its licence.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints "0 failed".
- The whole word `Linh` appears 0 times in the file.
- The whole word `Mun` appears only as the code identifier. Paste the count, and the list of contexts that remain.
- Paste `git diff --stat`.

## Return
The AGENTS.md report block.
