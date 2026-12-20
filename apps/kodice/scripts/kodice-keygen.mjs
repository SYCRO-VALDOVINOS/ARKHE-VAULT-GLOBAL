import fs from "node:fs";
import path from "node:path";
import { generateKeyPairPem } from "../lib/keys.mjs";

const { privatePem, publicPem } = generateKeyPairPem();
const outDir = process.env.KODICE_KEY_OUT || path.join(process.cwd(), ".kodice-keys");
fs.mkdirSync(outDir, { recursive: true, mode: 0o700 });
fs.writeFileSync(path.join(outDir, "private.pem"), privatePem, { mode: 0o600 });
fs.writeFileSync(path.join(outDir, "public.pem"), publicPem);

console.log("OK:", outDir);
console.log("Copia el contenido a variables de entorno KODICE_PRIVATE_KEY_PEM y KODICE_PUBLIC_KEY_PEM.");
console.log("NUNCA subas private.pem a git.");
