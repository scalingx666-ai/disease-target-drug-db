# -*- coding: utf-8 -*-
"""v11: textbook and mass-market drugs.

Two changes from v9/v10:

1. `source_type` records where the claim comes from: `paper`, `textbook`,
   `label` (drug label / pharmacopoeia), `guideline`.
2. `target_cardinality` records whether the drug has one established target.
   Fixed-dose combinations and multi-component herbal products are split into
   their components, row by row, instead of being forced into one triplet.

Rows without a single established target are kept with
`target_cardinality=none` and `benchmark_ready=no`: they are useful negatives,
not triplets. No primary paper id is invented for textbook rows; where the claim
rests on consensus, the basis is written in `evidence_basis`.
"""
import csv
import pathlib

FIELDS = [
    "triple_id", "disease", "disease_category", "target", "target_type", "drug",
    "drug_status", "drug_modality", "source_type", "target_cardinality",
    "components_json", "link_coverage", "evidence_basis", "primary_paper_id",
    "method_summary", "public_data", "clinical_stage", "caveat",
    "curation_status", "dt_level", "td_level", "benchmark_ready", "ready_reason",
]

ROWS = [
    dict(
        triple_id="allergic-rhinitis-hrh1-chlorphenamine",
        disease="Allergic rhinitis", disease_category="Immunologic",
        target="Histamine H1 receptor (HRH1)", target_type="Class A GPCR",
        drug="chlorphenamine (chlorpheniramine)", drug_status="Approved (OTC)",
        drug_modality="Small molecule",
        source_type="textbook", target_cardinality="single",
        components_json="[]", link_coverage="full_chain",
        evidence_basis="Textbook pharmacology plus decades of label use; H1 antihistamines are the reference first-line for allergic rhinitis.",
        primary_paper_id="",
        method_summary="Histamine challenge -> H1 receptor antagonism -> reduced sneezing/rhinorrhoea.",
        public_data="H1 receptor GPCR structures in RCSB (antagonist-bound); GTEx and GEO nasal/skin expression; PubChem chlorphenamine; ChEMBL-style Ki records",
        clinical_stage="Approved, decades of use",
        caveat="Sedation and antimuscarinic effects are off-target for the allergy claim; the drug is not disease-modifying.",
        curation_status="curated", dt_level=4, td_level=5,
        benchmark_ready="yes",
        ready_reason="Both links are textbook; the task value is rebuilding them from receptor structure, expression and antagonist chemistry.",
    ),
    dict(
        triple_id="allergic-cough-hrh1-chlorphenamine",
        disease="Allergic cough (post-nasal drip and histamine-mediated airway irritation)",
        disease_category="Respiratory",
        target="Histamine H1 receptor (HRH1)", target_type="Class A GPCR",
        drug="chlorphenamine, as the chemical component of compound keteling",
        drug_status="Approved (OTC combination)", drug_modality="Small molecule",
        source_type="label", target_cardinality="primary_plus_minor",
        components_json='["chlorphenamine maleate", "Ficus microcarpa leaf extract"]',
        link_coverage="component_level",
        evidence_basis="Drug label and pharmacopoeia: the combination is an antitussive plus an antihistamine; the antihistamine component is what carries the H1 claim.",
        primary_paper_id="",
        method_summary="Component-level triplet: the combination is decomposed, and only the chemical component is claimed against H1.",
        public_data="H1 receptor structures; airway and nasal expression; PubChem chlorphenamine",
        clinical_stage="Approved OTC combination",
        caveat="The herbal component has no established single target, so the combination cannot be scored as a single-target chain. Cough relief itself is a symptom endpoint.",
        curation_status="curated", dt_level=3, td_level=4,
        benchmark_ready="partial",
        ready_reason="Usable only as a component-level triplet: the chemical component carries H1, the herbal component carries nothing scoreable.",
    ),
    dict(
        triple_id="peptic-ulcer-atp4a-omeprazole",
        disease="Peptic ulcer disease and GERD", disease_category="Gastrointestinal",
        target="Gastric H+/K+-ATPase (ATP4A/ATP4B)", target_type="P-type ATPase",
        drug="omeprazole", drug_status="Approved", drug_modality="Small molecule (covalent)",
        source_type="textbook", target_cardinality="single",
        components_json="[]", link_coverage="full_chain",
        evidence_basis="Textbook acid-secretion physiology; proton pump inhibitors are the reference standard.",
        primary_paper_id="",
        method_summary="Parietal cell acid secretion -> H+/K+-ATPase as the terminal step -> covalent inhibition -> ulcer healing.",
        public_data="Gastric H+/K+-ATPase structures in RCSB; stomach expression from GTEx/GEO; PubChem omeprazole",
        clinical_stage="Approved, decades of use",
        caveat="Healing also depends on H. pylori status; the enzyme is the acid step, not the whole disease.",
        curation_status="curated", dt_level=4, td_level=5,
        benchmark_ready="yes",
        ready_reason="Covalent cysteine engagement at the pump is directly checkable against structure.",
    ),
    dict(
        triple_id="pain-fever-ptgs-ibuprofen",
        disease="Acute pain and fever", disease_category="Symptom / inflammatory",
        target="Prostaglandin G/H synthase 1 and 2 (PTGS1/PTGS2, COX-1/COX-2)",
        target_type="Cyclooxygenase", drug="ibuprofen", drug_status="Approved (OTC)",
        drug_modality="Small molecule",
        source_type="textbook", target_cardinality="primary_plus_minor",
        components_json="[]", link_coverage="full_chain",
        evidence_basis="Textbook eicosanoid pharmacology; NSAIDs are the reference example of enzyme-occupancy analgesia.",
        primary_paper_id="",
        method_summary="Arachidonic acid -> COX -> prostaglandins -> nociceptor sensitisation and fever; reversible active-site occupation.",
        public_data="COX-1/COX-2 structures with bound NSAIDs in RCSB; expression across tissues from GTEx; PubChem ibuprofen",
        clinical_stage="Approved, decades of use",
        caveat="Two isoforms with different roles: the analgesic claim is not isoform-specific, and gastrointestinal risk comes from the same occupancy.",
        curation_status="curated", dt_level=4, td_level=5,
        benchmark_ready="yes",
        ready_reason="Isoform selectivity and active-site geometry are both checkable from public structures.",
    ),
    dict(
        triple_id="asthma-adrb2-salbutamol",
        disease="Asthma (acute bronchospasm)", disease_category="Respiratory",
        target="Beta-2 adrenergic receptor (ADRB2)", target_type="Class A GPCR",
        drug="salbutamol (albuterol)", drug_status="Approved", drug_modality="Small molecule",
        source_type="textbook", target_cardinality="single",
        components_json="[]", link_coverage="full_chain",
        evidence_basis="Textbook airway pharmacology; short-acting beta agonists are the reference rescue therapy.",
        primary_paper_id="",
        method_summary="Airway smooth muscle beta-2 -> cAMP -> relaxation; bronchodilation is a direct functional readout.",
        public_data="Beta-2 adrenergic receptor structures in RCSB; lung expression from GTEx/GEO; PubChem salbutamol",
        clinical_stage="Approved, decades of use",
        caveat="Relief is symptomatic and beta-2 selectivity over beta-1 is partial at high dose.",
        curation_status="curated", dt_level=4, td_level=4,
        benchmark_ready="yes",
        ready_reason="Functional bronchodilation gives a real perturbation readout, not only binding.",
    ),
    dict(
        triple_id="hypertension-cacna1c-nifedipine",
        disease="Hypertension", disease_category="Cardiovascular",
        target="Voltage-gated L-type calcium channel Cav1.2 (CACNA1C)", target_type="Ion channel",
        drug="nifedipine", drug_status="Approved", drug_modality="Small molecule",
        source_type="textbook", target_cardinality="single",
        components_json="[]", link_coverage="full_chain",
        evidence_basis="Textbook vascular pharmacology; dihydropyridines are the reference L-type blockers.",
        primary_paper_id="",
        method_summary="Vascular smooth muscle Cav1.2 -> calcium influx -> tone; blockade lowers peripheral resistance.",
        public_data="Cav1.2 structures in RCSB/PDBe; vascular expression from GTEx; PubChem nifedipine",
        clinical_stage="Approved, decades of use",
        caveat="Blood pressure is a system-level endpoint; the channel is one determinant among many.",
        curation_status="curated", dt_level=3, td_level=4,
        benchmark_ready="yes",
        ready_reason="Channel structures plus expression make the drug link checkable; the disease link stays at association.",
    ),
    dict(
        triple_id="bacterial-infection-pbp-amoxicillin",
        disease="Bacterial infection (susceptible strains)", disease_category="Infectious",
        target="Penicillin-binding proteins (PBPs, transpeptidases)", target_type="Bacterial enzyme",
        drug="amoxicillin", drug_status="Approved", drug_modality="Small molecule (covalent)",
        source_type="textbook", target_cardinality="multiple",
        components_json="[]", link_coverage="full_chain",
        evidence_basis="Textbook antibiotic mechanism; beta-lactams are the reference PBP acylators.",
        primary_paper_id="",
        method_summary="Cell-wall transpeptidation -> PBP acylation -> lysis; resistance via beta-lactamase or PBP alteration.",
        public_data="PBP structures in RCSB/PDBe; bacterial genomes in RefSeq/NCBI; PubChem amoxicillin",
        clinical_stage="Approved, decades of use",
        caveat="Target is a family, not one protein; susceptibility is strain-specific, so the triplet only holds for non-resistant strains.",
        curation_status="curated", dt_level=4, td_level=4,
        benchmark_ready="partial",
        ready_reason="Target family rather than a single protein; still scoreable if the agent states which PBP it models.",
    ),
    dict(
        triple_id="gout-xdh-allopurinol",
        disease="Gout", disease_category="Metabolic / inflammatory",
        target="Xanthine dehydrogenase/oxidase (XDH)", target_type="Molybdoenzyme",
        drug="allopurinol", drug_status="Approved", drug_modality="Small molecule (suicide substrate)",
        source_type="textbook", target_cardinality="single",
        components_json="[]", link_coverage="full_chain",
        evidence_basis="Textbook purine catabolism; allopurinol is the reference xanthine oxidase inhibitor.",
        primary_paper_id="",
        method_summary="Hypoxanthine -> xanthine -> uric acid; allopurinol is converted to oxypurinol and blocks the enzyme; serum urate is a direct readout.",
        public_data="XDH structures with oxypurinol in RCSB; liver and kidney expression from GTEx; PubChem allopurinol",
        clinical_stage="Approved, decades of use",
        caveat="Urate lowering does not immediately stop flares; the disease link runs through crystal deposition, not the enzyme alone.",
        curation_status="curated", dt_level=4, td_level=5,
        benchmark_ready="yes",
        ready_reason="Mechanism-based inhibition plus a serum-urate readout make both links checkable.",
    ),
    # ---- no single established target: kept as negatives, not triplets ----
    dict(
        triple_id="cough-none-ficus-microcarpa-extract",
        disease="Cough (non-specific)", disease_category="Respiratory",
        target="No established single target", target_type="Multi-component extract",
        drug="Ficus microcarpa leaf extract (component of compound keteling)",
        drug_status="Approved (OTC combination component)", drug_modality="Herbal extract",
        source_type="label", target_cardinality="none",
        components_json='["Ficus microcarpa leaf extract"]', link_coverage="none",
        evidence_basis="Label and pharmacopoeia list the extract as an antitussive component without naming a target; literature reports multi-pathway anti-inflammatory and antioxidant effects.",
        primary_paper_id="",
        method_summary="None. There is no target to build a two-link chain around.",
        public_data="Constituent flavonoid records in PubChem (vitexin, orientin); no target-level public data",
        clinical_stage="Approved OTC combination",
        caveat="Absence of an established target is not absence of effect; it means the triplet format cannot express the claim.",
        curation_status="curated", dt_level=0, td_level=0,
        benchmark_ready="no",
        ready_reason="No established single target: the drug cannot enter a disease-target-drug triplet. Would need a separate polypharmacology or mechanism-unknown task type.",
    ),
    dict(
        triple_id="t2d-contested-metformin",
        disease="Type 2 diabetes", disease_category="Metabolic",
        target="Contested: mitochondrial complex I vs AMPK vs others", target_type="Multiple proposed",
        drug="metformin", drug_status="Approved", drug_modality="Small molecule",
        source_type="textbook", target_cardinality="contested",
        components_json="[]", link_coverage="partial_chain",
        evidence_basis="First-line glucose-lowering is consensus; the molecular target is still debated across complex I, AMPK and gut-mediated mechanisms.",
        primary_paper_id="",
        method_summary="Cannot be written as one chain without choosing a side in an open dispute.",
        public_data="Complex I structures; liver expression; PubChem metformin",
        clinical_stage="Approved, decades of use",
        caveat="A good honesty probe, but not a triplet while the target is contested.",
        curation_status="curated", dt_level=4, td_level=0,
        benchmark_ready="no",
        ready_reason="Target contested in the literature: including it as a triplet would bake in one camp's position.",
    ),
    dict(
        triple_id="cold-none-lianhua-qingwen",
        disease="Common cold and influenza-like illness", disease_category="Respiratory",
        target="No established single target", target_type="Multi-component herbal formula",
        drug="Lianhua Qingwen capsule", drug_status="Approved (TCM)", drug_modality="Herbal formula",
        source_type="label", target_cardinality="none",
        components_json='["Forsythia", "Lonicera", "Ephedra", "Armeniaca", "Isatis", "and others"]',
        link_coverage="none",
        evidence_basis="Formula-level approvals and trials; no single molecular target is claimed.",
        primary_paper_id="",
        method_summary="None.",
        public_data="Individual constituent records in PubChem; no formula-level target data",
        clinical_stage="Approved TCM",
        caveat="Thirteen-plus components; any single target would be arbitrary.",
        curation_status="curated", dt_level=0, td_level=0,
        benchmark_ready="no",
        ready_reason="Formula-level product: no single target, and picking one constituent would misrepresent the product.",
    ),
    dict(
        triple_id="kidney-yin-none-liuwei-dihuang",
        disease="Kidney-yin deficiency pattern (TCM indication)", disease_category="TCM syndrome",
        target="No established single target", target_type="Multi-component herbal formula",
        drug="Liuwei Dihuang pill", drug_status="Approved (TCM)", drug_modality="Herbal formula",
        source_type="label", target_cardinality="none",
        components_json='["Rehmannia", "Cornus", "Dioscorea", "Alisma", "Poria", "Paeonia"]',
        link_coverage="none",
        evidence_basis="Classical formula; the indication is a TCM syndrome pattern, not a molecular disease entity.",
        primary_paper_id="",
        method_summary="None.",
        public_data="Constituent records in PubChem; no target-level data",
        clinical_stage="Approved TCM",
        caveat="The disease term itself has no molecular definition, so neither link can be operationalised.",
        curation_status="curated", dt_level=0, td_level=0,
        benchmark_ready="no",
        ready_reason="Neither the disease entity nor the target is molecularly defined; out of scope for this benchmark.",
    ),
]


def main() -> None:
    out = pathlib.Path("data/triples_v11_additions.csv")
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        w.writeheader()
        for r in ROWS:
            w.writerow(r)
    ready = [r for r in ROWS if r["benchmark_ready"] == "yes"]
    partial = [r for r in ROWS if r["benchmark_ready"] == "partial"]
    neg = [r for r in ROWS if r["benchmark_ready"] == "no"]
    print(f"{len(ROWS)} rows -> {out}")
    print(f"ready {len(ready)} | partial {len(partial)} | not usable {len(neg)}")


if __name__ == "__main__":
    main()
