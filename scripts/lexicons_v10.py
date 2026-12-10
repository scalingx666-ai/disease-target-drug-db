# -*- coding: utf-8 -*-
"""v10 lexicon extensions: heme, hepatobiliary, functional GI, women's health,
cardiomyopathy, ILD, movement disorders, emerging infections, fungal disease,
rare genetic disease, ENT/eye, and musculoskeletal oncology."""

from lexicons_v9 import DISEASES, TARGETS, DRUGS


def _merge(mapping, additions):
    for key, syns in additions.items():
        base = mapping.get(key, [])
        merged = []
        for s in list(base) + list(syns):
            if s and s not in merged:
                merged.append(s)
        mapping[key] = merged


_merge(DISEASES, {
    # Heme
    "Acute myeloid leukemia": [
        "acute myeloid leukemia", "acute myeloid leukaemia", "aml",
        "acute promyelocytic leukemia", "acute promyelocytic leukaemia", "apl",
    ],
    "Chronic lymphocytic leukemia": [
        "chronic lymphocytic leukemia", "chronic lymphocytic leukaemia", "cll",
    ],
    "Diffuse large B-cell lymphoma": [
        "diffuse large b-cell lymphoma", "diffuse large b cell lymphoma", "dlbcl",
    ],
    "Hodgkin lymphoma": ["hodgkin lymphoma", "hodgkin's lymphoma", "hodgkin disease"],
    # Hepatobiliary
    "Cholangiocarcinoma": [
        "cholangiocarcinoma", "bile duct cancer", "biliary tract cancer",
        "intrahepatic cholangiocarcinoma", "extrahepatic cholangiocarcinoma",
    ],
    "Gallbladder cancer": ["gallbladder cancer", "gallbladder carcinoma"],
    # Functional GI
    "Irritable bowel syndrome": ["irritable bowel syndrome", "ibs"],
    "Functional dyspepsia": ["functional dyspepsia"],
    "Gastroparesis": ["gastroparesis", "delayed gastric emptying"],
    "Short bowel syndrome": ["short bowel syndrome", "short gut syndrome"],
    # Women's health
    "Adenomyosis": ["adenomyosis"],
    "Preterm birth": ["preterm birth", "premature birth", "preterm labor", "preterm labour"],
    "Gestational diabetes": ["gestational diabetes", "gestational diabetes mellitus", "gdm"],
    "Postpartum depression": ["postpartum depression", "postnatal depression"],
    # Cardiomyopathy / vascular
    "Dilated cardiomyopathy": ["dilated cardiomyopathy", "dcm"],
    "Hypertrophic cardiomyopathy": ["hypertrophic cardiomyopathy", "hcm"],
    "Myocarditis": ["myocarditis"],
    "Pericarditis": ["pericarditis"],
    "Peripheral artery disease": [
        "peripheral artery disease", "peripheral arterial disease", "pad",
        "peripheral vascular disease",
    ],
    # ILD
    "Hypersensitivity pneumonitis": ["hypersensitivity pneumonitis"],
    "Pulmonary alveolar proteinosis": ["pulmonary alveolar proteinosis", "pap"],
    "Bronchiolitis obliterans": ["bronchiolitis obliterans"],
    # Neurology / psychiatry
    "Essential tremor": ["essential tremor"],
    "Dystonia": ["dystonia"],
    "Ataxia": ["ataxia", "spinocerebellar ataxia"],
    "Attention-deficit/hyperactivity disorder": [
        "attention-deficit/hyperactivity disorder", "attention deficit hyperactivity disorder", "adhd",
    ],
    "Anorexia nervosa": ["anorexia nervosa"],
    "Panic disorder": ["panic disorder"],
    "Generalized anxiety disorder": ["generalized anxiety disorder", "generalised anxiety disorder", "gad"],
    # Infectious
    "Clostridioides difficile infection": [
        "clostridioides difficile infection", "clostridium difficile infection",
        "c. difficile infection", "cdi",
    ],
    "Helicobacter pylori infection": [
        "helicobacter pylori infection", "h. pylori infection", "helicobacter pylori",
    ],
    "Lyme disease": ["lyme disease", "borrelia burgdorferi infection"],
    "Syphilis": ["syphilis", "treponema pallidum infection"],
    "Gonorrhea": ["gonorrhea", "gonorrhoea"],
    "Chlamydia infection": ["chlamydia infection", "chlamydia trachomatis infection"],
    "Mpox": ["mpox", "monkeypox"],
    "Measles": ["measles", "rubeola"],
    # Fungal / parasitic
    "Cryptococcosis": ["cryptococcosis", "cryptococcal infection"],
    "Mucormycosis": ["mucormycosis", "zygomycosis"],
    "Histoplasmosis": ["histoplasmosis"],
    "Toxoplasmosis": ["toxoplasmosis"],
    "Cysticercosis": ["cysticercosis", "neurocysticercosis"],
    "Echinococcosis": ["echinococcosis", "hydatid disease"],
    # Rare genetic
    "Fabry disease": ["fabry disease", "anderson-fabry disease"],
    "Gaucher disease": ["gaucher disease"],
    "Pompe disease": ["pompe disease", "glycogen storage disease type ii"],
    "Wilson disease": ["wilson disease", "wilson's disease"],
    "Hereditary angioedema": ["hereditary angioedema", "hae"],
    "Alpha-1 antitrypsin deficiency": [
        "alpha-1 antitrypsin deficiency", "alpha1-antitrypsin deficiency", "aatd",
    ],
    # ENT / eye
    "Meniere disease": ["meniere disease", "ménière disease", "meniere's disease"],
    "Otitis media": ["otitis media", "middle ear infection"],
    "Vestibular schwannoma": ["vestibular schwannoma", "acoustic neuroma"],
    "Keratoconus": ["keratoconus"],
    "Cataract": ["cataract"],
    # Musculoskeletal oncology
    "Osteosarcoma": ["osteosarcoma", "osteogenic sarcoma"],
    "Ewing sarcoma": ["ewing sarcoma", "ewing's sarcoma"],
    "Chondrosarcoma": ["chondrosarcoma"],
})

_merge(TARGETS, {
    "ITGB2": ["ITGB2", "integrin beta 2", "integrin β2", "CD18"],
    "HDAC (class I/II)": ["HDAC", "histone deacetylase", "class I HDAC", "class II HDAC"],
    "IRF1": ["IRF1", "interferon regulatory factor 1"],
    "SCD": ["SCD", "stearoyl-CoA desaturase", "stearoyl CoA desaturase", "SCD1"],
    "PHD1": ["PHD1", "EGLN2", "prolyl hydroxylase 1"],
    "PHD2": ["PHD2", "EGLN1", "prolyl hydroxylase 2"],
    "MNK1": ["MNK1", "MKNK1", "MAPK-interacting kinase 1"],
    "eIF4E": ["eIF4E", "eukaryotic translation initiation factor 4E"],
})

_merge(DRUGS, {
    "lifitegrast": ["lifitegrast"],
    "TYA-018": ["TYA-018", "TYA018"],
    "tubastatin A": ["tubastatin A", "tubastatin-A"],
    "dimaprit": ["dimaprit"],
    "belinostat": ["belinostat", "PXD101"],
    "9-O-methoxyethylberberrubine bromide": [
        "9-O-methoxyethylberberrubine bromide", "9-O-methoxyethylberberrubine", "B1 derivative",
    ],
    "ISM012-042": ["ISM012-042", "ISM012042"],
    "entrectinib": ["entrectinib"],
    "ibrutinib": ["ibrutinib"],
    "pitavastatin": ["pitavastatin"],
    "prochlorperazine": ["prochlorperazine"],
})
