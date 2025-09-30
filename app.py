from flask import Flask, render_template, request
from algoritmo import evolutionary_algorithm, fitness, plot_board

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    solution, generations, elapsed, conflicts, board_image = None, None, None, None, None

    if request.method == "POST":
        n = int(request.form["n"])
        population_size = int(request.form["population"])
        mutation_rate = float(request.form["mutation"])

        solution, generations, elapsed = evolutionary_algorithm(
            n, population_size=population_size, mutation_rate=mutation_rate
        )
        conflicts = fitness(solution)

        # Guardar tablero en /static/
        filename = f"board_{n}.png"
        filepath = f"static/{filename}"
        plot_board(solution, filename=filepath)
        board_image = filename

    return render_template(
        "index.html",
        solution=solution,
        generations=generations,
        elapsed=elapsed,
        conflicts=conflicts,
        board_image=board_image
    )

if __name__ == "__main__":
    app.run(debug=True)



