from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score


# Synthetic labeled training examples
training_data = {
    "Groceries": [
        "Walmart groceries", "Costco groceries",
        "Target supermarket", "Whole Foods market",
        "Kroger grocery store", "Aldi groceries"
    ],
    "Dining": [
        "Chipotle restaurant", "McDonalds fast food",
        "Starbucks coffee", "Chick fil A restaurant",
        "Pizza Hut pizza", "Panera Bread cafe"
    ],
    "Transportation": [
        "Shell gas station", "Exxon fuel",
        "Uber ride", "Lyft ride",
        "Metro train ticket", "Chevron gas"
    ],
    "Entertainment": [
        "Netflix subscription", "Spotify music",
        "AMC movie theater", "Hulu streaming",
        "Disney streaming", "Concert tickets"
    ],
    "Shopping": [
        "Amazon online shopping", "Nike shoes",
        "Best Buy electronics", "Adidas clothing",
        "Apple electronics", "Shopping mall"
    ],
    "Housing": [
        "Apartment rent", "Monthly rent payment",
        "Housing rent", "Rental property payment",
        "Apartment lease", "House rent"
    ],
    "Income": [
        "Employer paycheck", "Salary deposit",
        "Payroll payment", "Direct deposit salary",
        "Monthly paycheck", "Employment income"
    ]
}


def train_model():
    descriptions = []
    categories = []

    for category, examples in training_data.items():
        for description in examples:
            descriptions.append(description)
            categories.append(category)

    model = Pipeline([
        ("vectorizer", TfidfVectorizer(
            analyzer="char_wb",
            ngram_range=(2, 4)
        )),
        ("classifier", LogisticRegression(
            max_iter=1000
        ))
    ])

    model.fit(descriptions, categories)
    return model


def predict_category(model, description):
    prediction = model.predict([description])[0]
    score = model.predict_proba([description]).max()

    return prediction, float(score)


if __name__ == "__main__":
    model = train_model()

    test_data = [
        ("Safeway grocery store", "Groceries"),
        ("Publix supermarket", "Groceries"),
        ("Taco Bell restaurant", "Dining"),
        ("Dunkin coffee", "Dining"),
        ("BP gas station", "Transportation"),
        ("Uber trip", "Transportation"),
        ("Movie theater tickets", "Entertainment"),
        ("Music streaming subscription", "Entertainment"),
        ("Online clothing shopping", "Shopping"),
        ("Samsung electronics", "Shopping"),
        ("Residential rent payment", "Housing"),
        ("Apartment rental fee", "Housing"),
        ("Biweekly salary deposit", "Income"),
        ("Company payroll deposit", "Income")
    ]

    descriptions = [item[0] for item in test_data]
    actual = [item[1] for item in test_data]

    predicted = model.predict(descriptions)

    accuracy = accuracy_score(actual, predicted)

    print("FinSight AI - Machine Learning Model")
    print("Model successfully trained!")
    print(f"Synthetic test accuracy: {accuracy:.2%}")

    for description in descriptions:
        category, score = predict_category(
            model, description
        )
        print(f"{description}: {category} ({score:.1%})")