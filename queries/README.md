# Competency question queries

The competency questions from Section 2.1 of the report, written as queries for both knowledge bases.

| File | What |
| --- | --- |
| `cq_owl.dl` | DL queries (Manchester syntax) for `supermarket.ttl` |
| `cq_datalog.rls` | Query rules for `supermarket.rls`, one `qX_Y_...` predicate per question |

## Running

**OWL:** open `supermarket.ttl` in Protege, start HermiT, open the DL Query tab, paste one query at a time and tick "Instances".

Or without Protege: `run_owl_queries.py` runs HermiT on `supermarket.rdf` through owlready2 (needs Java and `pip install owlready2`) and prints consistency, unsatisfiable classes and the results of every query:

```powershell
python queries\run_owl_queries.py
```

**Datalog:** the query rules use predicates from `supermarket.rls`, so both files need to run together. Join them and run the joined file with Nemo (`nmo`, or paste it into the Nemo web app):

```powershell
Get-Content supermarket.rls, queries\cq_datalog.rls | Set-Content all_queries.rls
```

Don't commit `all_queries.rls`; it is only a joined copy.

## Expected Datalog results

These were checked with a small stand-in evaluator, not with Nemo yet. Run them in Nemo once and update the table if anything differs.

| CQ | Predicate | Result |
| --- | --- | --- |
| 1.1 | `q1_1_veganType` | frozenPeas, vegetableNoodleBox |
| 1.1 | `q1_1_vegetarianType` | frozenPeas, honeyOatBar, margheritaPizza, vegetableNoodleBox |
| 1.1 | `q1_1_nonVegetarianType` | caesarSalad, fruitGummies, parmesanWedge, rawChickenBreast, satayChickenWrap |
| 1.2 | `q1_2_typeContains` | e.g. satayChickenWrap: glutenCereals, peanuts, soybeans (peanuts found 2 levels down via sataySauce) |
| 1.2 | `q1_2_itemRisk` | e.g. noodleBox_0015 gets peanuts from recall9 (undeclared peanut), on top of its recipe allergens |
| 1.3 | `q1_3_risk` | noodleBox_0015, wrap_0088, wrap_0089, wrap_0090 |
| 1.3 | `q1_3_noRecordedRisk` | gummies, noodleBox_0012/0014, peas, pizzas, raw chicken, salads |
| 1.3 | `q1_3_insufficientInfo` | oatBar_0031, parmesan_0600, pie_0700 |
| 2.1 | `q2_1_misstored` | pizza_0412 (fridgeA), noodleBox_0014 (backroomShelf) |
| 2.2 | `q2_2_temperatureAlert` | gummies_0008, salad_0300 (both in fridgeB) |
| 3.1 | `q3_1_crossContamination` | wrap_0088 (below raw chicken), salad_0201 (next to raw chicken) |
| 3.2 | `q3_2_freeFromViolation` | noodleBox_0015 (peanuts), wrap_0090 (peanuts), oatBar_0031 (listedNuts) |
| 3.3 | `q3_3_possiblyContaminated` | salad_0201, salad_0204 (2 steps; parmesan_0600 is in another unit, so not) |
| 4.1 | `q4_1_toRemove` | wrap_0088, noodleBox_0015 (recalled), salad_0202 (past use-by) |
| 4.2 | `q4_2_sameBatch` | wrap_0088 (batch42), noodleBox_0015 (batch50) |
| 4.2 | `q4_2_sameSupplier` | wrap_0089 (supplierB), noodleBox_0012 (supplierA) |
| 4.3 | `q4_3_failed` | fridgeB |
| 4.3 | `q4_3_unchecked` | coldRoom |

## OWL results

The full output is saved in `results_owl.md` every time the script runs. From `run_owl_queries.py` (HermiT): the ontology is **consistent** and has **no unsatisfiable classes**.

| CQ | Query | Instances |
| --- | --- | --- |
| 1.1 | `VeganProduct` | noodleBox_0012/0014/0015, peas_0500 |
| 1.1 | `VegetarianProduct` | the vegan ones + oatBar_0031, pizza_0412, pizza_0413 |
| 1.1 | `NonVegetarianProduct` | gummies, parmesan_0600, raw chicken, salads, wraps |
| 1.1 | `NonVeganProduct` | the non-vegetarian ones + oatBar_0031, pizzas |
| 1.2 | `Product and (containsAllergen value peanuts)` | wrap_0088, wrap_0089, wrap_0090 |
| 1.2 | `Allergen and (inverse (containsAllergen) value wrap_0088)` | glutenCereals, peanuts, soybeans |
| 1.3 | `PeanutRiskProduct` / `unsafeFor value alice` | noodleBox_0015, wrap_0088, wrap_0089, wrap_0090 |
| 1.3 | `PeanutFreeProduct` | gummies_0007, gummies_0008 only |
| 2.1 | `MisstoredProduct` | noodleBox_0014, pizza_0412 |
| 2.2 | `TemperatureAlertProduct` | gummies_0008, salad_0300 |
| 3.1 | `CrossContaminationRiskProduct` | salad_0201, wrap_0088 |
| 3.2 | `FreeFromViolationProduct` | noodleBox_0015, oatBar_0031, wrap_0090 |
| 3.3 | `ContaminatedProduct` | rawChicken_0101 |
| 3.3 | one step of spread | salad_0201 only |
| 4.1 | `ProductToRemove` | noodleBox_0015, salad_0202, wrap_0088 |
| 4.2 | `Product and (fromBatch some RecalledBatch)` | noodleBox_0015, wrap_0088 |
| 4.2 | `ProductToInspect` | noodleBox_0012, wrap_0089 + the recalled noodleBox_0015, wrap_0088 |
| 4.3 | `UnitFailedInCurrentAudit` | fridgeB |
| 4.3 | `UnitWithFailedCheck` | fridgeB, freezer1 (freezer1 failed in the November audit) |
| 4.3 | `StorageUnit and not UnitCheckedInCurrentAudit` | none |

Where both formalisms answer, they give the same products. mysteryPie is neither vegetarian nor non-vegetarian in both, because its recipe is incomplete.

## Where OWL cannot answer

- **1.3:** "no peanut risk" is never proven under the open world. `PeanutFreeProduct` only finds the two fruitGummies items, because that class says so explicitly. Datalog puts 13 items under "no recorded risk".
- **3.2:** OWL cannot join "the allergen the zone excludes" with "the same allergen in the product" through a variable. `FreeFromViolationProduct` therefore lists all 14 allergens as a union, one case per allergen. A new allergen means a new case in the definition, where Datalog needs no change.
- **3.3:** no repeated spread and no "same storage unit" check. OWL finds salad_0201 (one step), Datalog also finds salad_0204 (two steps).
- **4.2:** `ProductToInspect` also returns the recalled products, because OWL cannot subtract `RecalledProduct`.
- **4.3:** `StorageUnit and not UnitCheckedInCurrentAudit` stays empty, because a missing check might just be unrecorded.
