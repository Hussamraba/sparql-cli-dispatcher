# Module 9 Week A – Applied Lab: KG Construction

## Overview

This project builds a small recipes knowledge graph using RDF and Turtle. The ontology models recipes, cuisines, ingredients, and authors. Apache Jena Fuseki serves as the triple store, and SPARQL queries are executed both locally with rdflib and remotely through Fuseki.

## Ontology Design

The ontology contains four major concepts:

* Recipe
* Cuisine
* Primary Ingredient
* Author

Each recipe has:

* name
* cuisine
* primary ingredient
* author
* publication year

Cuisine and ingredient resources are annotated with SKOS labels using:

* skos:prefLabel
* skos:altLabel

One design decision was representing cuisines and ingredients as resources instead of plain strings. This enables semantic search and label disambiguation using SKOS.

## Additional skos:altLabels

Additional alternative labels include:

* italiano → Italian
* Français → French
* Mexicano → Mexican
* Aubergine → Eggplant
* Poultry → Chicken
* Jasmine rice → Rice

## Running

Start Fuseki:

```bash
docker compose up -d
```

Load the dataset:

```bash
python load_dataset.py
```

Run tests:

```bash
pytest tests/ -v
```
