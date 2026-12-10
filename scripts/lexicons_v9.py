# -*- coding: utf-8 -*-
"""v9 lexicon extensions for the v9 curated/query additions."""

from lexicons_v8 import DISEASES, TARGETS, DRUGS


def _merge(mapping, additions):
    for key, syns in additions.items():
        base = mapping.get(key, [])
        merged = []
        for s in list(base) + list(syns):
            if s and s not in merged:
                merged.append(s)
        mapping[key] = merged


_merge(DISEASES, {
    "Acinetobacter baumannii infection": [
        "acinetobacter baumannii infection", "acinetobacter baumannii", "a. baumannii",
    ],
    "Adherent-invasive Escherichia coli infection": [
        "adherent-invasive escherichia coli", "adherent invasive escherichia coli",
        "aiec infection", "aiec",
    ],
    "Enterobacteriaceae infection": [
        "enterobacteriaceae infection", "enterobacteriaceae",
    ],
    "Tuberculosis": [
        "tuberculosis", "mycobacterium tuberculosis",
    ],
    "Periodontitis": [
        "periodontitis", "periodontal disease",
    ],
    "Autosomal dominant polycystic kidney disease": [
        "autosomal dominant polycystic kidney disease", "adpkd",
    ],
    "Liver fibrosis": [
        "liver fibrosis", "hepatic fibrosis",
    ],
    "Tubulointerstitial fibrosis": [
        "tubulointerstitial fibrosis", "renal fibrosis", "kidney fibrosis",
    ],
    "Circadian rhythm disorder": [
        "circadian rhythm disorder", "circadian rhythm disorders",
        "circadian disruption", "circadian rhythm disturbance",
    ],
    "Migraine": ["migraine", "migraine headache"],
    "Neuropathic pain": ["neuropathic pain", "nerve pain"],
    "Fibromyalgia": ["fibromyalgia"],
    "Insomnia": ["insomnia", "sleep initiation and maintenance disorder"],
    "Obstructive sleep apnea": ["obstructive sleep apnea", "obstructive sleep apnoea", "osa"],
    "Narcolepsy": ["narcolepsy"],
    "Opioid use disorder": ["opioid use disorder", "opioid dependence"],
    "Alcohol use disorder": ["alcohol use disorder", "alcohol dependence"],
    "Schizophrenia": ["schizophrenia"],
    "Bipolar disorder": ["bipolar disorder", "bipolar"],
    "Post-traumatic stress disorder": ["post-traumatic stress disorder", "ptsd"],
    "Obsessive-compulsive disorder": ["obsessive-compulsive disorder", "ocd"],
    "Atopic dermatitis": ["atopic dermatitis", "eczema"],
    "Allergic rhinitis": ["allergic rhinitis", "hay fever"],
    "Systemic lupus erythematosus": ["systemic lupus erythematosus", "lupus"],
    "Sjogren syndrome": ["sjogren syndrome", "sjögren syndrome", "sjogren"],
    "Systemic sclerosis": ["systemic sclerosis", "scleroderma"],
    "Sepsis": ["sepsis", "septic shock"],
    "Acute respiratory distress syndrome": ["acute respiratory distress syndrome", "ards"],
    "Acute kidney injury": ["acute kidney injury", "aki"],
    "Sarcopenia": ["sarcopenia"],
    "Frailty": ["frailty", "frail"],
    "Cachexia": ["cachexia"],
    "Heart failure": ["heart failure", "congestive heart failure"],
    "Atrial fibrillation": ["atrial fibrillation"],
    "Pulmonary arterial hypertension": ["pulmonary arterial hypertension", "pulmonary hypertension"],
    "Chronic obstructive pulmonary disease": ["chronic obstructive pulmonary disease", "copd"],
    "Cystic fibrosis": ["cystic fibrosis"],
    "Bronchiectasis": ["bronchiectasis"],
    "Inflammatory bowel disease": ["inflammatory bowel disease", "ibd", "crohn disease", "ulcerative colitis"],
})

_merge(TARGETS, {
    "LolE": ["LolE", "LolE lipoprotein transporter"],
    "LolCDE complex": ["LolCDE", "LolCDE complex", "LolC", "LolD"],
    "DNA gyrase": ["DNA gyrase", "gyrase", "GyrA", "GyrB"],
    "SERPINB9": ["SERPINB9", "Spi6"],
    "Tubulin polymerisation": ["tubulin polymerisation", "tubulin polymerization", "tubulin", "microtubule polymerisation"],
    "TGF-beta/PPAR signalling": ["TGF-beta", "TGF-β", "PPAR signalling", "PPAR signaling", "PPAR"],
    "TGF-beta/Smad-JAK/STAT signalling": ["TGF-beta/Smad", "TGF-β/Smad", "JAK/STAT", "JAK-STAT"],
    "CRY1": ["CRY1", "cryptochrome 1", "cryptochrome-1"],
    "SRC": ["SRC", "Src kinase", "c-Src"],
})

_merge(DRUGS, {
    "abaucin": ["abaucin"],
    "enterololin": ["enterololin"],
    "aldoxorubicin": ["aldoxorubicin"],
    "quarfloxin": ["quarfloxin"],
    "azilsartan medoxomil": ["azilsartan medoxomil", "azilsartan"],
    "mebendazole": ["mebendazole"],
    "withaferin A": ["withaferin A", "withaferin-A"],
    "lubiprostone": ["lubiprostone"],
    "dihydroergotamine": ["dihydroergotamine", "DHE"],
})
