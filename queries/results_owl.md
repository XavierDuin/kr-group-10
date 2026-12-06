# OWL query results

Made by `run_owl_queries.py` with HermiT on `supermarket.rdf`. Don't edit by hand; rerun the script.

- Consistent: yes
- Unsatisfiable classes: none

| CQ | Query | Instances | Subclasses |
| --- | --- | --- | --- |
| 1.1 | `VeganProduct` | noodleBox_0012, noodleBox_0014, noodleBox_0015, peas_0500 | FrozenPeas, VegetableNoodleBox |
| 1.1 | `VegetarianProduct` | noodleBox_0012, noodleBox_0014, noodleBox_0015, oatBar_0031, peas_0500, pizza_0412, pizza_0413 | FrozenPeas, HoneyOatBar, MargheritaPizza, VeganProduct, VegetableNoodleBox |
| 1.1 | `NonVegetarianProduct` | gummies_0007, gummies_0008, parmesan_0600, rawChicken_0101, rawChicken_0102, salad_0201, salad_0202, salad_0204, salad_0300, wrap_0088, wrap_0089, wrap_0090 | CaesarSalad, FruitGummies, ParmesanWedge, RawChickenBreast, SatayChickenWrap |
| 1.1 | `NonVeganProduct` | gummies_0007, gummies_0008, oatBar_0031, parmesan_0600, pizza_0412, pizza_0413, rawChicken_0101, rawChicken_0102, salad_0201, salad_0202, salad_0204, salad_0300, wrap_0088, wrap_0089, wrap_0090 | CaesarSalad, FruitGummies, HoneyOatBar, MargheritaPizza, NonVegetarianProduct, ParmesanWedge, RawChickenBreast, SatayChickenWrap |
| 1.2 | `AllergenContainingProduct` | noodleBox_0012, noodleBox_0014, noodleBox_0015, oatBar_0031, parmesan_0600, pie_0700, pizza_0412, pizza_0413, salad_0201, salad_0202, salad_0204, salad_0300, wrap_0088, wrap_0089, wrap_0090 | CaesarSalad, HoneyOatBar, MargheritaPizza, MysteryPie, ParmesanWedge, SatayChickenWrap, VegetableNoodleBox |
| 1.2 | `Product and (containsAllergen value peanuts)` | wrap_0088, wrap_0089, wrap_0090 | SatayChickenWrap |
| 1.2 | `Product and (containsAllergen value glutenCereals)` | noodleBox_0012, noodleBox_0014, noodleBox_0015, oatBar_0031, pie_0700, pizza_0412, pizza_0413, wrap_0088, wrap_0089, wrap_0090 | HoneyOatBar, MargheritaPizza, MysteryPie, SatayChickenWrap, VegetableNoodleBox |
| 1.2 | `Allergen and (inverse (containsAllergen) value wrap_0088)` | glutenCereals, peanuts, soybeans |  |
| 1.3 | `PeanutRiskProduct` | noodleBox_0015, wrap_0088, wrap_0089, wrap_0090 | SatayChickenWrap |
| 1.3 | `Product and (unsafeFor value alice)` | noodleBox_0015, wrap_0088, wrap_0089, wrap_0090 | PeanutRiskProduct, SatayChickenWrap |
| 1.3 | `PeanutFreeProduct` | gummies_0007, gummies_0008 | FruitGummies |
| 2.1 | `MisstoredProduct` | noodleBox_0014, pizza_0412 |  |
| 2.2 | `TemperatureAlertProduct` | gummies_0008, salad_0300 |  |
| 3.1 | `CrossContaminationRiskProduct` | salad_0201, wrap_0088 |  |
| 3.2 | `FreeFromViolationProduct` | noodleBox_0015, oatBar_0031, wrap_0090 |  |
| 3.2 | `Product and (hasAllergenRisk value peanuts) and (storedIn some (StoreZone and (excludesAllergen value peanuts)))` | noodleBox_0015, wrap_0090 |  |
| 3.2 | `Product and (hasAllergenRisk value listedNuts) and (storedIn some (StoreZone and (excludesAllergen value listedNuts)))` | oatBar_0031 |  |
| 3.3 | `ContaminatedProduct` | rawChicken_0101 |  |
| 3.3 | `UnsealedProduct and (adjacentTo some (ContaminatedProduct and UnsealedProduct))` | salad_0201 |  |
| 4.1 | `ProductToRemove` | noodleBox_0015, salad_0202, wrap_0088 | PastUseByProduct, RecalledProduct |
| 4.1 | `RecalledProduct` | noodleBox_0015, wrap_0088 |  |
| 4.1 | `PastUseByProduct` | salad_0202 |  |
| 4.2 | `Product and (fromBatch some RecalledBatch)` | noodleBox_0015, wrap_0088 | RecalledProduct |
| 4.2 | `ProductToInspect` | noodleBox_0012, noodleBox_0015, wrap_0088, wrap_0089 | RecalledProduct |
| 4.2 | `SupplierWithRecall` | supplierA, supplierB |  |
| 4.3 | `UnitFailedInCurrentAudit` | fridgeB |  |
| 4.3 | `UnitWithFailedCheck` | freezer1, fridgeB | UnitFailedInCurrentAudit |
| 4.3 | `StorageUnit and not UnitCheckedInCurrentAudit` | (none) |  |
