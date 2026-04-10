


from flask import Flask, render_template, request

app = Flask(__name__)

#  Your data
scores = [38,48.17,57.28,59.77,62.50,68.72,70.67,71.34,71.61,71.94,72.44,74,74.11,74.89,75.34,76.16,76.78,77.78,77.89,78.11,78.83,80.11,81.67,82.45,83.06,83.78,84.44,84.83,87.39,89,89.83,93.39,98.17,98.56,99.06,100]
ranks = [200000,175386,99248,80666,63194,34607,28350,26838,25608,25390,23288,19505,19139,18696,16657,15003,13827,12129,11944,11615,10487,8657,6780,6108,5402,4512,4191,3898,3252,1631,1302,414,10,5,1,1]


#  Piecewise Linear Interpolation
def linear_interpolation(x, y, value):
    n = len(x)

    # If outside range
    if value < min(x) or value > max(x):
        return "Out of range"

    for i in range(n - 1):
        if x[i] <= value <= x[i+1] or x[i] >= value >= x[i+1]:
            x1, x2 = x[i], x[i+1]
            y1, y2 = y[i], y[i+1]

            # Linear interpolation formula
            return y1 + (y2 - y1) * ((value - x1) / (x2 - x1))

    return "Error"


@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        try:
            board = float(request.form.get("board", 0))
            kcet = float(request.form.get("kcet", 0))
    
            #  Validation
            if board < 0 or board > 300 or kcet < 0 or kcet > 180:
                result = "Invalid input! Enter marks in valid range."
    
            else:
                #  Normalize
                board_norm = (board / 300) * 100
                kcet_norm = (kcet / 180) * 100
    
                final_score = (board_norm * 0.5) + (kcet_norm * 0.5)
    
                #  Predict rank
                result = int(round(linear_interpolation(scores, ranks, final_score)))

        except:
            result="Error in input!"
                

    return render_template("index.html", result=result)


if  __name__=="__main__":
    app.run()
