"""
Agente 2: ItemMaster Guardian & Inventory Optimizer
Matrícula: 185003

"""

from dataclasses import dataclass
from typing import Dict, List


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


if __name__ == "__main__":
    agente = ItemMasterGuardian()
    agente.mostrar_resumen_catalogo()