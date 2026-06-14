# Module 9 Week A – Applied Lab: KG Construction and SPARQL CLI Dispatcher

## Overview

This repo includes two related Module 9 Week A projects:

* A recipes knowledge graph built in Turtle for the core lab.
* A SPARQL CLI dispatcher for the Honors Track stretch assignment.

The dispatcher maps fixed natural-language intents to SPARQL queries against a publications Fuseki dataset, using an integration-style publications ontology.

## SPARQL CLI Dispatcher

`query.py` dispatches fixed intents to the following SPARQL query types:

| Intent | Description | SPARQL type |
|---|---|---|
| `list authors at NeurIPS` | Return all authors with papers published at NeurIPS | SELECT |
| `papers per topic` | Count papers grouped by topic | SELECT |
| `top 5 cited` | Return the five papers with the highest citation counts | SELECT |
| `paper graph` | Construct the RDF graph for papers | CONSTRUCT |
| `has prolific author` | Check whether any author has written more than 10 papers | ASK |

### Running the dispatcher

1. Start Fuseki:

```bash
docker compose up -d
```

2. Load the publications dataset into the `publications` dataset:

```bash
curl -X POST --data-binary @data/publications.ttl http://localhost:3030/publications/data
```

3. Run a dispatch intent:

```bash
python query.py "list authors at NeurIPS"
```

4. Use `--endpoint` to override the SPARQL endpoint URL if needed:

```bash
python query.py --endpoint http://localhost:3030/publications/sparql "top 5 cited"
```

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
