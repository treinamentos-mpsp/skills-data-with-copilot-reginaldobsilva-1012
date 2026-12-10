"""Módulo 2 — Manipulação de DataFrames com pandas.

Complete cada função com o apoio do GitHub Copilot. Prefira operações
vetorizadas e evite alterar o DataFrame original (use ``.copy()``).

Valide com:  ``python lab/check.py --module pandas``
"""
from __future__ import annotations

import pandas as pd


def load_wines(path: str) -> pd.DataFrame:
    """Leia o CSV em ``path`` e retorne um DataFrame do pandas."""
    # Prompt sugerido: "Leia o arquivo CSV em path com pandas e retorne o DataFrame."
    return pd.read_csv(path)


def clean_ratings(df: pd.DataFrame) -> pd.DataFrame:
    """Converta a coluna ``rating`` para numérico e remova as linhas cujo
    ``rating`` seja nulo. Retorne o DataFrame limpo."""
    cleaned = df.copy()
    cleaned["rating"] = pd.to_numeric(cleaned["rating"], errors="coerce")
    return cleaned.dropna(subset=["rating"])


def top_varieties_by_avg_rating(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    """Retorne as ``n`` variedades com maior média de ``rating`` (colunas:
    variety, avg_rating), ordenadas da maior para a menor."""
    ratings = df[["variety", "rating"]].copy()
    ratings["rating"] = pd.to_numeric(ratings["rating"], errors="coerce")
    return (
        ratings.groupby("variety", as_index=False)["rating"]
        .mean()
        .rename(columns={"rating": "avg_rating"})
        .sort_values("avg_rating", ascending=False)
        .head(n)
        .reset_index(drop=True)
    )


def add_rating_category(df: pd.DataFrame) -> pd.DataFrame:
    """Adicione a coluna ``rating_category`` com as faixas: "Baixa" (< 85),
    "Média" (85 a 90) e "Alta" (> 90). Dica: use ``pd.cut``."""
    categorized = df.copy()
    rating = pd.to_numeric(categorized["rating"], errors="coerce")
    categorized["rating_category"] = pd.Series(pd.NA, index=categorized.index, dtype="string")
    categorized.loc[rating < 85, "rating_category"] = "Baixa"
    categorized.loc[rating.between(85, 90, inclusive="both"), "rating_category"] = "Média"
    categorized.loc[rating > 90, "rating_category"] = "Alta"
    return categorized


def enrich_with_country(df: pd.DataFrame) -> pd.DataFrame:
    """Adicione a coluna ``country`` extraindo o último trecho após a vírgula de
    ``region`` (ex.: "Mendocino, California" -> "California")."""
    enriched = df.copy()
    enriched["country"] = enriched["region"].str.rsplit(",", n=1).str[-1].str.strip()
    return enriched
