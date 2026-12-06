# Runs the OWL competency question queries (cq_owl.dl) with HermiT through owlready2.
# Usage (from the repo root): python queries/run_owl_queries.py
# Needs Java and: pip install owlready2
import os
from owlready2 import (World, Thing, Not, Inverse, sync_reasoner,
                       OwlReadyInconsistentOntologyError)

HERE = os.path.dirname(os.path.abspath(__file__))
ONTO_FILE = os.path.join(HERE, "..", "supermarket.rdf")  # owlready2 can't read Turtle

world = World()
onto = world.get_ontology("file://" + ONTO_FILE.replace("\\", "/")).load()
o = onto  # short name for the queries below


# Each query: (competency question, query text as in cq_owl.dl, class expression)
def queries():
    return [
        ("1.1", "VeganProduct", o.VeganProduct),
        ("1.1", "VegetarianProduct", o.VegetarianProduct),
        ("1.1", "NonVegetarianProduct", o.NonVegetarianProduct),
        ("1.1", "NonVeganProduct", o.NonVeganProduct),
        ("1.2", "AllergenContainingProduct", o.AllergenContainingProduct),
        ("1.2", "Product and (containsAllergen value peanuts)",
         o.Product & o.containsAllergen.value(o.peanuts)),
        ("1.2", "Product and (containsAllergen value glutenCereals)",
         o.Product & o.containsAllergen.value(o.glutenCereals)),
        ("1.2", "Allergen and (inverse (containsAllergen) value wrap_0088)",
         o.Allergen & Inverse(o.containsAllergen).value(o.wrap_0088)),
        ("1.3", "PeanutRiskProduct", o.PeanutRiskProduct),
        ("1.3", "Product and (unsafeFor value alice)",
         o.Product & o.unsafeFor.value(o.alice)),
        ("1.3", "PeanutFreeProduct", o.PeanutFreeProduct),
        ("2.1", "MisstoredProduct", o.MisstoredProduct),
        ("2.2", "TemperatureAlertProduct", o.TemperatureAlertProduct),
        ("3.1", "CrossContaminationRiskProduct", o.CrossContaminationRiskProduct),
        ("3.2", "FreeFromViolationProduct", o.FreeFromViolationProduct),
        ("3.2", "Product and (hasAllergenRisk value peanuts) and (storedIn some (StoreZone and (excludesAllergen value peanuts)))",
         o.Product & o.hasAllergenRisk.value(o.peanuts)
         & o.storedIn.some(o.StoreZone & o.excludesAllergen.value(o.peanuts))),
        ("3.2", "Product and (hasAllergenRisk value listedNuts) and (storedIn some (StoreZone and (excludesAllergen value listedNuts)))",
         o.Product & o.hasAllergenRisk.value(o.listedNuts)
         & o.storedIn.some(o.StoreZone & o.excludesAllergen.value(o.listedNuts))),
        ("3.3", "ContaminatedProduct", o.ContaminatedProduct),
        ("3.3", "UnsealedProduct and (adjacentTo some (ContaminatedProduct and UnsealedProduct))",
         o.UnsealedProduct & o.adjacentTo.some(o.ContaminatedProduct & o.UnsealedProduct)),
        ("4.1", "ProductToRemove", o.ProductToRemove),
        ("4.1", "RecalledProduct", o.RecalledProduct),
        ("4.1", "PastUseByProduct", o.PastUseByProduct),
        ("4.2", "Product and (fromBatch some RecalledBatch)",
         o.Product & o.fromBatch.some(o.RecalledBatch)),
        ("4.2", "ProductToInspect", o.ProductToInspect),
        ("4.2", "SupplierWithRecall", o.SupplierWithRecall),
        ("4.3", "UnitFailedInCurrentAudit", o.UnitFailedInCurrentAudit),
        ("4.3", "UnitWithFailedCheck", o.UnitWithFailedCheck),
        ("4.3", "StorageUnit and not UnitCheckedInCurrentAudit",
         o.StorageUnit & Not(o.UnitCheckedInCurrentAudit)),
    ]


# Wrap every query in a named helper class so HermiT classifies it
qlist = queries()
helpers = []
with onto:
    for i, (cq, text, expr) in enumerate(qlist):
        helper = type("Query%d" % i, (Thing,), {})
        helper.equivalent_to.append(expr)
        helpers.append(helper)

try:
    with onto:
        sync_reasoner(world, infer_property_values=True, debug=0)
except OwlReadyInconsistentOntologyError:
    print("Ontology is INCONSISTENT")
    raise SystemExit(1)

bad = [c.name for c in world.inconsistent_classes()]
print("Ontology is consistent")
print("Unsatisfiable classes:", ", ".join(bad) if bad else "none")
print()

# Results go to the terminal and to results_owl.md (a Markdown table)
md = ["# OWL query results", "",
      "Made by `run_owl_queries.py` with HermiT on `supermarket.rdf`. Don't edit by hand; rerun the script.", "",
      "- Consistent: yes",
      "- Unsatisfiable classes: " + (", ".join(bad) if bad else "none"), "",
      "| CQ | Query | Instances | Subclasses |",
      "| --- | --- | --- | --- |"]

for (cq, text, expr), helper in zip(qlist, helpers):
    inst = sorted(i.name for i in helper.instances())
    subs = sorted(c.name for c in helper.descendants()
                  if c is not helper and c.name != text and not c.name.startswith("Query"))
    print("CQ %s  %s" % (cq, text))
    print("   instances: %s" % (", ".join(inst) if inst else "(none)"))
    if subs:
        print("   subclasses: %s" % ", ".join(subs))
    md.append("| %s | `%s` | %s | %s |" % (cq, text, ", ".join(inst) or "(none)", ", ".join(subs)))

out_file = os.path.join(HERE, "results_owl.md")
with open(out_file, "w", encoding="utf8") as f:
    f.write("\n".join(md) + "\n")
print()
print("Saved to", out_file)
