import test from "node:test";
import assert from "node:assert/strict";
import crypto from "node:crypto";
import fs from "node:fs/promises";
import path from "node:path";
import os from "node:os";
import { sellarInteraccion, verificarInteraccion } from "../lib/seal.mjs";
import { appendRegistro, findByInteractionId } from "../lib/store.mjs";

test("seal + store + verify round-trip", async () => {
  const tmp = await fs.mkdtemp(path.join(os.tmpdir(), "kodice-test-"));
  process.env.KODICE_STORE = path.join(tmp, "registros.jsonl");

  const { privateKey, publicKey } = crypto.generateKeyPairSync("ed25519");
  const r = sellarInteraccion({
    input: { q: "test" },
    output: "lectura simbólica demo",
    responsable: "TEST",
    obra_ref: "T1",
    privateKey,
  });

  await appendRegistro(r);
  const found = await findByInteractionId(r.interaction_id);
  assert.ok(found, "registro encontrado en store");

  const v = verificarInteraccion(found, publicKey);
  assert.equal(v.hashValido, true);
  assert.equal(v.firmaValida, true);

  await fs.rm(tmp, { recursive: true, force: true });
});
