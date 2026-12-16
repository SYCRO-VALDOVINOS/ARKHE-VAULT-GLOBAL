// ARKHE-VAULT-GLOBAL | NO DESPLEGADO | NO AUDITADO EXTERNAMENTE | V24 ABIERTO | 51% Humano / 49% IA
// ARKHE-VAULT-GLOBAL | SYCRO-VALDOVINOS | 51% Humano / 49% IA | CC BY-NC-ND 4.0
// SPDX-License-Identifier: CC-BY-NC-ND-4.0
pragma solidity ^0.8.0;
contract ArkheLicense {
    address public owner;
    uint256 public licensePrice = 0.1 ether;
    mapping(address => bool) public licensedEntities;
    event LicenciaComprada(address indexed empresa, uint256 monto);
    constructor() { owner = msg.sender; }
    function comprarLicenciaComercial() public payable {
        require(msg.value >= licensePrice, "Pago insuficiente");
        licensedEntities[msg.sender] = true;
        emit LicenciaComprada(msg.sender, msg.value);
    }
}
