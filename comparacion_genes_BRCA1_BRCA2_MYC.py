import pandas as pd
from Bio.Seq import Seq

# Secuencias de referencia (primeros 150 pb de la región codificante CDS en Homo sapiens GRCh38)
secuencias_referencia = {
    "BRCA1": {
        "refseq_mrna": "NM_007294.4",
        "cromosoma": "17q21.31",
        "longitud_genomica_pb": 81189,
        "longitud_proteina_aa": 1863,
        "exones": 24,
        "rol": "Supresor de tumores",
        "cds_150pb": "ATGGATTTATCTGCTCTTCGCGTTGAAGAAGTACAAAATGTCATTAATGCTATGCAGAAAATCTTAGAGTGTCCCATCTGTCTGGAGTTGATCAAGGAACCTGTCTCCACAAAGTGTGACCACATATTTTGCAAATTTTGCATGCTGAAA"
    },
    "BRCA2": {
        "refseq_mrna": "NM_000059.4",
        "cromosoma": "13q13.1",
        "longitud_genomica_pb": 85183,
        "longitud_proteina_aa": 3418,
        "exones": 27,
        "rol": "Supresor de tumores",
        "cds_150pb": "ATGCCTATTGGATCCAAAGAGAGGCCAACATTTTTTGAAATTTTTAAGACACGCTGCAACAAAGCAGATTTAGGACCAATAAGTCTTAATTGGTTTGAAGAACTTTCTTCAGAAGCTCCACCCTATAATTCTGAACCTGCAGAAGAATCT"
    },
    "MYC": {
        "refseq_mrna": "NM_002467.6",
        "cromosoma": "8q24.21",
        "longitud_genomica_pb": 7518,
        "longitud_proteina_aa": 454,
        "exones": 3,
        "rol": "Proto-oncogén",
        "cds_150pb": "ATGGATTTTTTTCGGGTAGTGGAAAACCAGCAGCCTCCCGCGACGATGCCCCTCAACGTTAGCTTCACCAACAGGAACTATGACCTCGACTACGACTCGGTGCAGCCGTATTTCTACTGCGACGAGGAGGAGAACTTCTACCAGCAGCAG"
    }
}

def analizar_secuencias(datos):
    resultados = []
    for gen, info in datos.items():
        seq = info["cds_150pb"]
        longitud = len(seq)
        gc_pct = round((seq.count("G") + seq.count("C")) / longitud * 100, 2)
        
        # Traducción a aminoácidos (usando Biopython si está instalado, o tabla estándar)
        try:
            proteina_inicio = str(Seq(seq).translate())
        except Exception:
            proteina_inicio = "Requiere Biopython (pip install biopython)"
            
        resultados.append({
            "Gen": gen,
            "RefSeq": info["refseq_mrna"],
            "Locus": info["cromosoma"],
            "Rol": info["rol"],
            "Longitud_Gen_pb": info["longitud_genomica_pb"],
            "Proteina_aa": info["longitud_proteina_aa"],
            "Exones": info["exones"],
            "GC_Fragmento_%": gc_pct,
            "Peptido_N_terminal_50aa": proteina_inicio
        })
    return pd.DataFrame(resultados)

def identidad_por_pares(seq1, seq2):
    coincidencias = sum(a == b for a, b in zip(seq1, seq2))
    return round(coincidencias / min(len(seq1), len(seq2)) * 100, 2)

if __name__ == "__main__":
    df_comparacion = analizar_secuencias(secuencias_referencia)
    print("=== TABLA COMPARATIVA DE GENES DE REFERENCIA ===")
    print(df_comparacion.to_string(index=False))
    
    print("\n=== IDENTIDAD DE SECUENCIA (PRIMEROS 150 PB CDS) ===")
    genes = list(secuencias_referencia.keys())
    for i in range(len(genes)):
        for j in range(i + 1, len(genes)):
            g1, g2 = genes[i], genes[j]
            ident = identidad_por_pares(secuencias_referencia[g1]["cds_150pb"], secuencias_referencia[g2]["cds_150pb"])
            print(f"{g1} vs {g2}: {ident}% de identidad posicional")
            
    df_comparacion.to_csv("analisis_genes_salida.csv", index=False)
