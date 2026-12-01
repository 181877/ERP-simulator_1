from itemmaster_guardian_185003 import ItemMasterGuardian


def test_transaccion_valida_sku_activo():
    agente = ItemMasterGuardian()
    valido, msg = agente.validar_transaccion_model_checking("MB-B650", 2)
    assert valido is True
    assert "[OK]" in msg


def test_transaccion_dispara_alerta_temprana():
    agente = ItemMasterGuardian()
    valido, msg = agente.validar_transaccion_model_checking("CPU-RYZEN-7", 2)
    assert valido is True
    assert "ALERTA TEMPRANA" in msg


def test_bloqueo_sku_obsoleto():
    agente = ItemMasterGuardian()
    valido, msg = agente.validar_transaccion_model_checking("PSU-750W", 1)
    assert valido is False
    assert "Obsoleto" in msg


def test_bloqueo_inventario_negativo():
    agente = ItemMasterGuardian()
    valido, msg = agente.validar_transaccion_model_checking("SSD-1TB-NVME", 50)
    assert valido is False
    assert "inventario negativo" in msg