"""
Agente 2: ItemMaster Guardian & Inventory Optimizer
Matrícula: 185003
"""

from dataclasses import dataclass
from typing import Dict, List, Tuple


@dataclass
class ItemSKU:
    sku: str
    nombre: str
    estado: str  # "Activo", "Obsoleto", "Bloqueado"
    stock_actual: int
    safety_stock: int
    umbral_alerta_temprana: int  # Propuesta de mejora al esquema JSON (EarlyWarningThreshold)
    lead_time_dias: int
    consumo_diario: int


class ItemMasterGuardian:
    def __init__(self):
        # Catálogo maestro inicial (Item Master) con la propiedad UmbralAlertaTemprana
        self.catalogo: Dict[str, ItemSKU] = {
            "GAMING-PC-01": ItemSKU("GAMING-PC-01", "Gaming PC High-End", "Activo", 12, 5, 10, 3, 2),
            "MB-B650": ItemSKU("MB-B650", "Motherboard B650", "Activo", 18, 10, 15, 5, 3),
            "CPU-RYZEN-7": ItemSKU("CPU-RYZEN-7", "CPU Ryzen 7", "Activo", 11, 8, 14, 7, 2),
            "RAM-16GB-DDR5": ItemSKU("RAM-16GB-DDR5", "RAM 16GB DDR5", "Activo", 25, 10, 18, 4, 4),
            "SSD-1TB-NVME": ItemSKU("SSD-1TB-NVME", "SSD 1TB NVMe", "Activo", 9, 8, 12, 6, 2),
            "PSU-750W": ItemSKU("PSU-750W", "Power Supply 750W", "Obsoleto", 4, 5, 10, 8, 1),
            "GPU-RTX": ItemSKU("GPU-RTX", "Graphics Card RTX", "Bloqueado", 2, 5, 10, 10, 1),
        }

        # Estructura de dependencias (BOM): Padre -> Lista de componentes hijos
        self.grafo_bom: Dict[str, List[str]] = {
            "GAMING-PC-01": ["MB-B650", "PSU-750W", "GPU-RTX"],
            "MB-B650": ["CPU-RYZEN-7", "RAM-16GB-DDR5", "SSD-1TB-NVME"],
            "CPU-RYZEN-7": [],
            "RAM-16GB-DDR5": [],
            "SSD-1TB-NVME": [],
            "PSU-750W": [],
            "GPU-RTX": [],
        }

    def mostrar_resumen_catalogo(self):
        print("=" * 70)
        print(" ITEMMASTER GUARDIAN & INVENTORY OPTIMIZER (Matrícula: 185003)")
        print("=" * 70)
        print(f"{'SKU':<15} | {'Estado':<10} | {'Stock':<6} | {'Safety':<6} | {'UmbralAlerta':<12}")
        print("-" * 70)
        for item in self.catalogo.values():
            print(
                f"{item.sku:<15} | {item.estado:<10} | {item.stock_actual:<6} | "
                f"{item.safety_stock:<6} | {item.umbral_alerta_temprana:<12}"
            )
        print("=" * 70)

    # ALGORITMO 1: MODEL CHECKING (Lógica Proposicional)
    # Regla KB: TransaccionValida <=> Existe(sku) ∧ Activo(sku) ∧ ¬InventarioNegativo(sku, qty)
    
    def validar_transaccion_model_checking(self, sku: str, cantidad_salida: int) -> Tuple[bool, str]:
        existe = sku in self.catalogo
        if not existe:
            return False, f"[BLOQUEO LÓGICO] SKU '{sku}' no existe en el catálogo maestro."

        item = self.catalogo[sku]
        es_activo = item.estado == "Activo"
        sin_inventario_negativo = (item.stock_actual - cantidad_salida) >= 0

        # Evaluación proposicional: P ∧ Q ∧ R
        if es_activo and sin_inventario_negativo:
            stock_restante = item.stock_actual - cantidad_salida
            if stock_restante <= item.umbral_alerta_temprana:
                return True, (
                    f"[OK + ALERTA TEMPRANA] Movimiento permitido para {sku}. "
                    f"Stock restante ({stock_restante}) <= UmbralAlertaTemprana ({item.umbral_alerta_temprana})."
                )
            return True, f"[OK] Movimiento válido para {sku}. Stock restante: {stock_restante}."

        motivos = []
        if not es_activo:
            motivos.append(f"estado='{item.estado}' (debe ser 'Activo')")
        if not sin_inventario_negativo:
            motivos.append(
                f"inventario negativo (stock={item.stock_actual}, salida={cantidad_salida})"
            )

        return False, f"[BLOQUEO LÓGICO] Movimiento rechazado para {sku}: {', '.join(motivos)}."


if __name__ == "__main__":
    agente = ItemMasterGuardian()
    agente.mostrar_resumen_catalogo()

    print("\n--- FASE 1: MODEL CHECKING (Lógica Proposicional) ---")
    pruebas = [
        ("MB-B650", 2),       # Válido normal
        ("CPU-RYZEN-7", 2),   # Válido pero dispara Alerta Temprana
        ("PSU-750W", 1),      # Bloqueado por Obsoleto
        ("GPU-RTX", 5),       # Bloqueado por Bloqueado + Inventario Negativo
    ]
    for sku, qty in pruebas:
        _, mensaje = agente.validar_transaccion_model_checking(sku, qty)
        print(mensaje)