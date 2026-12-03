
import ast
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def normalize_code(code):
    """Remove comments and unnecessary whitespace."""
    code = re.sub(r"#.*", "", code)
    code = re.sub(r"\s+", " ", code)
    return code.strip()


def calculate_similarity(code1, code2):
    """Calculate similarity using TF-IDF and cosine similarity."""

    code1 = normalize_code(code1)
    code2 = normalize_code(code2)

    if not code1 or not code2:
        return 0.0

    vectorizer = TfidfVectorizer(
        analyzer="char",
        ngram_range=(2, 5)
    )

    try:
        vectors = vectorizer.fit_transform([code1, code2])
        score = cosine_similarity(vectors[0], vectors[1])[0][0]
        return round(float(score) * 100, 2)
    except ValueError:
        return 0.0


def calculate_structure_similarity(code1, code2):
    """Compare Python syntax tree structures."""

    try:
        tree1 = ast.dump(ast.parse(code1), include_attributes=False)
        tree2 = ast.dump(ast.parse(code2), include_attributes=False)

        return calculate_similarity(tree1, tree2)

    except SyntaxError:
        return 0.0


def analyze_code(code1, code2):
    """Return the comparison results."""

    text_score = calculate_similarity(code1, code2)
    structure_score = calculate_structure_similarity(code1, code2)

    final_score = round(
        (text_score * 0.6) + (structure_score * 0.4), 2
    )

    return {
        "text_similarity": text_score,
        "structure_similarity": structure_score,
        "overall_similarity": final_score
    }
