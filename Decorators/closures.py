# Closures



def make_multiplier(factor):
    def multiply(x):
        return factor * x
    return multiply

double = make_multiplier(factor=2)
triple = make_multiplier(factor=3)

# print(double(x= 12))
# print(triple(x = 5))


def make_classifier(threshold):
    def classify(score):
        return "positive" if score >= threshold else "negative"
    return classify
strict = make_classifier(threshold=0.8)
leanient = make_classifier(threshold=0.6)

scores = [0.1,0.24,0.01,0.9,0.97]
print([strict(score) for score in scores])
print([leanient(score) for score in scores])














