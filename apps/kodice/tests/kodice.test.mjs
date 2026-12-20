import test from "node:test";
import assert from "node:assert/strict";
import crypto from "node:crypto";
import { canonicalize } from "../lib/canonical.mjs";
import { sellarInteraccion, verificarInteraccion } from "../lib/seal.mjs";

test("canonical determinista", () => {
  assert.equal(canonicalize({ b: 1, a: 2 }), canonicalize({ a: 2, b: 1 }));
  assert.equal(canonicalize({ b: 1, a: 2 }), '{"a":2,"b":1}');
});

test("sellado y verificación Ed25519", () => {
  const { privateKey, publicKey } = crypto.generateKeyPairSync("ed25519");
  const r = sellarInteraccion({
    input: { x: 1 },
    output: "Hola simbólico",
    responsable: "ARKHE-VALDOVINOS",
    obra_ref: "TEST",
    privateKey,
  });
  const v = verificarInteraccion(r, publicKey);
  assert.equal(v.hashValido, true);
  assert.equal(v.firmaValida, true);

  const alterado = { ...r, output_hash: "00".repeat(32) };
  const v2 = verificarInteraccion(alterado, publicKey);
  assert.equal(v2.hashValido, false);
});
