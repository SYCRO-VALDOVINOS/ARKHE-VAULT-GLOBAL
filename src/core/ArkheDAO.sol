// ARKHE-VAULT-GLOBAL | NO DESPLEGADO | NO AUDITADO EXTERNAMENTE | V24 ABIERTO | 51% Humano / 49% IA
// ARKHE-VAULT-GLOBAL | SYCRO-VALDOVINOS | 51% Humano / 49% IA | CC BY-NC-ND 4.0
// SPDX-License-Identifier: CC-BY-NC-ND-4.0
pragma solidity ^0.8.0;
contract ArkheDAO {
    struct Propuesta { string descripcion; uint256 votosSi; uint256 votosNo; bool ejecutada; }
    mapping(uint256 => Propuesta) public propuestas;
    uint256 public totalPropuestas;
    address public autorHumano;
    constructor() { autorHumano = msg.sender; }
    function crearPropuesta(string memory _desc) public {
        require(msg.sender == autorHumano, "Solo el autor");
        propuestas[totalPropuestas] = Propuesta(_desc, 0, 0, false);
        totalPropuestas++;
    }
    function votar(uint256 _id, bool _aFavor) public {
        Propuesta storage p = propuestas[_id];
        require(!p.ejecutada, "Ya ejecutada");
        if (_aFavor) p.votosSi += 1; else p.votosNo += 1;
    }
    function ejecutarPropuesta(uint256 _id) public {
        Propuesta storage p = propuestas[_id];
        require(msg.sender == autorHumano, "Solo autor");
        require(p.votosSi > p.votosNo, "Sin mayoria");
        p.ejecutada = true;
    }
}
