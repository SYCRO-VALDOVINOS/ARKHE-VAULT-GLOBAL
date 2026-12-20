import crypto from "node:crypto";

export function loadPrivateKey(pem = process.env.KODICE_PRIVATE_KEY_PEM) {
  if (!pem) throw new Error("Falta KODICE_PRIVATE_KEY_PEM");
  return crypto.createPrivateKey(pem);
}

export function loadPublicKey(pem = process.env.KODICE_PUBLIC_KEY_PEM) {
  if (!pem) throw new Error("Falta KODICE_PUBLIC_KEY_PEM");
  return crypto.createPublicKey(pem);
}

export function generateKeyPairPem() {
  const { privateKey, publicKey } = crypto.generateKeyPairSync("ed25519");
  return {
    privatePem: privateKey.export({ type: "pkcs8", format: "pem" }).toString(),
    publicPem: publicKey.export({ type: "spki", format: "pem" }).toString(),
  };
}
