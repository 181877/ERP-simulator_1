// =====================================================================
// Agente 2: ItemMaster Guardian & Inventory Optimizer (Matrícula: 185003)
// Fase 1: Carga inicial del catálogo maestro (Item Master) y estructura BOM
// =====================================================================

// 1. Limpieza preventiva para pruebas repetibles
MATCH (n:ItemSKU) DETACH DELETE n;

// 2. Creación de nodos del catálogo maestro con UmbralAlertaTemprana
CREATE (pc:ItemSKU {
    sku: 'GAMING-PC-01',
    nombre: 'Gaming PC High-End',
    estado: 'Activo',
    stockActual: 12,
    safetyStock: 5,
    umbralAlertaTemprana: 10,
    leadTimeDias: 3
}),
(mb:ItemSKU {
    sku: 'MB-B650',
    nombre: 'Motherboard B650',
    estado: 'Activo',
    stockActual: 18,
    safetyStock: 10,
    umbralAlertaTemprana: 15,
    leadTimeDias: 5
}),
(cpu:ItemSKU {
    sku: 'CPU-RYZEN-7',
    nombre: 'CPU Ryzen 7',
    estado: 'Activo',
    stockActual: 11,
    safetyStock: 8,
    umbralAlertaTemprana: 14,
    leadTimeDias: 7
}),
(ram:ItemSKU {
    sku: 'RAM-16GB-DDR5',
    nombre: 'RAM 16GB DDR5',
    estado: 'Activo',
    stockActual: 25,
    safetyStock: 10,
    umbralAlertaTemprana: 18,
    leadTimeDias: 4
}),
(ssd:ItemSKU {
    sku: 'SSD-1TB-NVME',
    nombre: 'SSD 1TB NVMe',
    estado: 'Activo',
    stockActual: 9,
    safetyStock: 8,
    umbralAlertaTemprana: 12,
    leadTimeDias: 6
}),
(psu:ItemSKU {
    sku: 'PSU-750W',
    nombre: 'Power Supply 750W',
    estado: 'Obsoleto',
    stockActual: 4,
    safetyStock: 5,
    umbralAlertaTemprana: 10,
    leadTimeDias: 8
}),
(gpu:ItemSKU {
    sku: 'GPU-RTX',
    nombre: 'Graphics Card RTX',
    estado: 'Bloqueado',
    stockActual: 2,
    safetyStock: 5,
    umbralAlertaTemprana: 10,
    leadTimeDias: 10
}),

// 3. Relaciones de dependencia estructural (BOM)
(pc)-[:REQUIRES]->(mb),
(pc)-[:REQUIRES]->(psu),
(pc)-[:REQUIRES]->(gpu),
(mb)-[:REQUIRES]->(cpu),
(mb)-[:REQUIRES]->(ram),
(mb)-[:REQUIRES]->(ssd);