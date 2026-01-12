from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        try:
            # INPUT
            waktu_kedatangan = float(request.form["kedatangan"])
            waktu_pelayanan = float(request.form["pelayanan"])

            # KONVERSI KE LAJU
            lamda = 1 / waktu_kedatangan   # λ
            mu = 1 / waktu_pelayanan      # μ
            c = 2                          # jumlah pelayan

            # UTILISASI
            rho = lamda / (c * mu)

            if rho >= 1:
                return render_template(
                    "index.html",
                    error="⚠️ Sistem tidak stabil karena ρ ≥ 1"
                )

            # RUMUS M/M/2 (PENDEKATAN SEDERHANA UNTUK TUGAS)
            W = 1 / (mu - lamda / c)
            Wq = lamda**2 / (2 * mu * (mu - lamda / c))

            return render_template(
                "hasil.html",
                lamda=lamda,
                mu=mu,
                rho=rho,
                W=W,
                Wq=Wq
            )

        except:
            return render_template(
                "index.html",
                error="Input tidak valid"
            )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
