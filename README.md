# AI CODE PLAGIARISM DETECTOR
## Project Report

**Project Type:** Python / Artificial Intelligence Project  
**Interface:** Streamlit  
**Programming Language:** Python  
**Repository:** [AI-Code-Plagiarism-Detector](https://github.com/pendyalatharun14-a11y/AI-Code-Plagiarism-Detector)

---

## 1. Abstract

The AI Code Plagiarism Detector is a Python-based application designed to compare two Python source-code files and identify similarities between them.

The application provides an easy-to-use web interface developed using Streamlit. Users can upload two Python files and compare them to obtain text similarity, structure similarity, and overall similarity percentages.

The system displays the comparison results and provides a message indicating whether the detected similarity is low, moderate, or high. It helps users identify potentially similar code and supports manual code review.

## 2. Introduction

Code plagiarism is a concern in programming education, software development, and collaborative coding environments. Two programs may perform the same task while using different variable names, function names, or coding styles.

This project aims to make code comparison easier by providing a tool that analyzes two Python programs and presents their similarity results in a simple visual format.

## 3. Objectives

- Compare two Python source-code files.
- Identify similarities between the submitted programs.
- Calculate text similarity.
- Calculate structural similarity.
- Generate an overall similarity percentage.
- Display results through a Streamlit interface.
- Provide understandable similarity-level messages.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application interface |
| Git | Version control |
| GitHub | Project hosting |
| VS Code | Development environment |

## 5. Project Structure

```text
AI-Code-Plagiarism-Detector/
│
├── app.py
├── student1.py
├── student2.py
├── .gitignore
│
├── utils/
│   └── plagiarism_checker.py
│
└── venv/
```

The `venv` directory is the local Python virtual environment and is excluded from GitHub using `.gitignore`.

## 6. Working Methodology

The application follows these steps:

1. The user opens the Streamlit application.
2. The user uploads the first Python file.
3. The user uploads the second Python file.
4. The user clicks the Compare Code button.
5. The application processes both source files.
6. The comparison module calculates similarity measurements.
7. The application displays the results.

The displayed measurements include:

- **Text Similarity:** Similarity between the source-code text.
- **Structure Similarity:** Similarity between the code structures.
- **Overall Similarity:** Combined similarity result produced by the application.

## 7. Main Modules

### 7.1 app.py

This is the main application file. It provides the Streamlit interface, accepts uploaded Python files, starts the comparison process, and displays the results.

### 7.2 plagiarism_checker.py

This module contains the code-comparison functionality. The visible implementation returns three values:

- `text_similarity`
- `structure_similarity`
- `overall_similarity`

### 7.3 student1.py and student2.py

These files are sample Python programs used to test the application with different code examples.

## 8. User Interface

The application provides:

- Project title: AI Code Plagiarism Detector.
- Two Python file upload controls.
- A Compare Code button.
- A comparison results section.
- Similarity percentages.
- A similarity-level message.

The interface is designed to make the comparison process simple and understandable.

## 9. Testing and Results

The application was tested using two sample Python programs.

### Test Case 1: Similar programs

The sample programs contained similar functionality but used different function names and variable names.

**Observed result:**

| Measurement | Result |
|---|---:|
| Text Similarity | 14.51% |
| Structure Similarity | 89.43% |
| Overall Similarity | 44.48% |

The application displayed a moderate similarity message.

### Test Case 2: Identical programs

The same sample program was uploaded as both input files.

**Observed result:**

| Measurement | Result |
|---|---:|
| Text Similarity | 100% |
| Structure Similarity | 100% |
| Overall Similarity | 100% |

The application displayed a high similarity warning and recommended manual review.

*Note: These results are from the screenshots of the tests performed.*

## 10. Advantages

- Simple and user-friendly interface.
- Supports uploading two Python files.
- Displays multiple similarity measurements.
- Provides quick comparison results.
- Useful for learning and demonstrating code-comparison concepts.
- Can be extended with additional analysis features.

## 11. Limitations

- The current application is designed for Python files.
- Similarity percentages do not prove plagiarism.
- Similar programs may be independently written.
- More advanced testing is needed for different coding styles and complex programs.
- Results should be interpreted through manual review.

## 12. Future Enhancements

Possible improvements include:

- Support for additional programming languages.
- Advanced abstract syntax tree comparison.
- Detection of renamed variables and functions.
- Identification of reordered code blocks.
- Side-by-side code comparison.
- Detailed downloadable comparison reports.
- Larger-scale testing with diverse code samples.

## 13. Conclusion

The AI Code Plagiarism Detector demonstrates how Python and Streamlit can be used to develop a simple source-code comparison application.

The project accepts two Python files and presents text, structural, and overall similarity measurements through a web interface.

It provides a useful foundation for further development in source-code analysis and similarity detection. The project also demonstrates practical experience with Python programming, modular code organization, web application development, and GitHub version control.

## 14. GitHub Repository

**Project Name:** AI Code Plagiarism Detector

**GitHub Link:**  
https://github.com/pendyalatharun14-a11y/AI-Code-Plagiarism-Detector

