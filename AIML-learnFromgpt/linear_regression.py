# declaring class because it has states(w,b) to maintain
class LinearRegression:
    def __init__(self):
        # we are setting w and b as 0, gradient descent will optimize this
        self.w = 0
        self.b = 0

    def predict(self, x):
        return self.w * x + self.b  # wx+b

    # filt will fine tune w and b
    def fit(self, X, y):
        learning_rate = 0.01  # we decide it, based on model performance we can change
        epochs = 1000
        for epoch in range(epochs):
            for x, actual in zip(X, y):
               """
               X = [1,2,3]
               y = [3,5,7]
               for this zip maps 1-->3, 2-->5 and 3-->7
               """ 
               prediction = self.predict(x)
               # gradient formula for weight
               # 2*(wx+b -y)*x
               dw = 2 *(prediction - actual) * x
               # gradient formula for bias
               # 2*(wx+b -y)
               db = 2 *(prediction - actual)

               # now gradient descent
               # new weight = old_weight - learning_rate * dw
               self.w = self.w - learning_rate * dw
               self.b = self.b - learning_rate * db


X = [1, 2, 3]
y = [3, 5, 7]

model = LinearRegression()
print(model.__dict__)

model.fit(X, y)

print(model.w)
print(model.b)

prediction = model.predict(4)

print(prediction)


# will this program works, yes but for large datasets like 10 million records it would become very slow.
# loops in python are relatively slow for heavy numerical computation, so ML engineer almost never write numerical code using python loops when they can avoid it
# to overcome this issue we can use numpy