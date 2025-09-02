from flask import Flask, request, jsonify, session, redirect, url_for, render_template
from flask_session import Session
from main import run_backtest_pipeline
from modules.db_handler import init_db, save_results
import os, json

app = Flask(__name__)
# Secret & session config
app.secret_key = "your-secret-key-here"
app.config["SESSION_TYPE"] = "filesystem"
Session(app)
init_db()   

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route('/api/symbols')
def get_symbols():
    # Load the JSON data
    with open('symbols.json', 'r') as f:
        symbols = json.load(f)
    return jsonify(symbols)

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json() or {}
    # Run pipeline
    result = run_backtest_pipeline(
        symbol=data.get("ticker", ""),
        start_date=data.get("start_date", ""),
        end_date=data.get("end_date", ""),
        initial_cash=float(data.get("initial_capital", 0)),
        short_window=int(data.get("sma_short", 0)),
        long_window=int(data.get("sma_long", 0))
    )

    # If error
    if not result.get("success"):
        return jsonify({
            "errors": {"pipeline": result.get("error")},
            "trace": result.get("trace")
        }), 400

    db_data = {
        'ticker': data.get('ticker'),
        'start_date':str(data.get('start_date')),
        'end_date': str(data.get('end_date')),
        'initial_capital': float(data.get('initial_capital')),
        'sma_short': int(data.get('sma_short')),
        'sma_long': int(data.get('sma_long')),
        'final_capital': result['results'].get('final_capital'),
        'sharpe_ratio': result['results'].get('sharpe_ratio'),
        'win_loss_ratio': result['results'].get('win_loss_ratio'),
        'avg_trade_return': result['results'].get('avg_trade_return'),
        'max_drawdown': result['results'].get('max_drawdown'),
        'plot_price': result['results'].get('plot_price'),
        'plot_portfolio': result['results'].get('plot_portfolio'),
        'plot_drawdown': result['results'].get('plot_drawdown')
    }

    # Save the result into the database
    save_results(db_data)

    # Save to session
    session["backtest_results"] = result["results"]
    return jsonify({"message": "Success"}), 200

@app.route("/results", methods=["GET"])
def results():
    results = session.get("backtest_results")
    if not results:
        return redirect(url_for("index"))

    # Unpack for template
    return render_template(
        "results.html",
        final_capital=results["final_capital"],
        sharpe_ratio=results["sharpe_ratio"],
        win_loss_ratio=results["win_loss_ratio"],   
        avg_trade_return=results["avg_trade_return"],
        max_drawdown=results["max_drawdown"],
        positions=results["positions"],
        plot_price=results["plot_price"],
        plot_portfolio=results["plot_portfolio"],
        plot_drawdown=results["plot_drawdown"]
    )

if __name__ == "__main__":
    app.run(debug=True)
