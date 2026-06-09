"""Three SPARQL queries against the recipes ontology."""


def q1():
    """Q1 — List all recipes and their names."""
    return """
PREFIX : <http://aispire.example.org/recipes/>

SELECT ?recipe ?name
WHERE {
    ?recipe a :Recipe ;
            :name ?name .
}
"""


def q2():
    """Q2 — List all Italian recipes matching either skos:prefLabel "Italian"
    OR skos:altLabel "italiano".
    """
    return """
PREFIX : <http://aispire.example.org/recipes/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?recipe ?name
WHERE {
    ?recipe a :Recipe ;
            :name ?name ;
            :cuisine ?cuisine .

    ?cuisine (skos:prefLabel|skos:altLabel) ?label .

    FILTER(
        LCASE(STR(?label)) = "italian" ||
        LCASE(STR(?label)) = "italiano"
    )
}
"""


def q3():
    """Q3 — List recipes published after 2020 with their primary ingredient."""
    return """
PREFIX : <http://aispire.example.org/recipes/>

SELECT ?recipe ?ingredient
WHERE {
    ?recipe a :Recipe ;
            :year ?year ;
            :primaryIngredient ?ingredient .

    FILTER(?year > 2020)
}
"""