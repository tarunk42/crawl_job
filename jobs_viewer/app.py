import subprocess, pathlib, pandas as pd
from dash import Dash, html, dash_table, Input, Output

# ── constants ────────────────────────────────────────────────
ROOT   = pathlib.Path(__file__).resolve().parents[1]
DATA   = ROOT / "aws_uk_software.jsonl"
SPIDER = ["poetry", "run", "scrapy", "crawl", "aws_uk_software"]

# ── helpers ──────────────────────────────────────────────────
COLS = ["job_number", "title", "team", "loc", "posted", "url"]

def load_df() -> pd.DataFrame:
    if not DATA.exists():
        return pd.DataFrame(columns=COLS)

    # read JSON‐Lines
    df = pd.read_json(DATA, lines=True)

    # rename “date”→“posted” if needed
    if "posted" not in df.columns and "date" in df.columns:
        df = df.rename(columns={"date": "posted"})

    # clean up whitespace but keep the raw string for display
    df["posted"] = (
        df["posted"]
          .astype(str)
          .str.replace(r"\s{2,}", " ", regex=True)
          .str.strip()
    )

    # (optional) if you still want a true datetime for sorting, do it in a separate column:
    df["posted_dt"] = pd.to_datetime(
        df["posted"], format="%B %d, %Y", errors="coerce"
    )

    # build Markdown links
    if "url" in df.columns:
        df["url"] = df["url"].apply(lambda u: f"[link]({u})")

    # finally, use the raw‐string “posted” for display and sort by “posted_dt”
    return (
        df
        .reindex(columns=COLS + ["posted_dt"], fill_value="")
        .sort_values("posted_dt", ascending=False, na_position="last")
        .drop(columns="posted_dt")
    )




# ── Dash app ─────────────────────────────────────────────────
app = Dash(__name__, title="AWS UK Jobs")

app.layout = html.Div(
    [
        html.H3("AWS UK — Software & ML Roles"),
        html.Button("Refresh now", id="refresh", n_clicks=0),
        html.Span(id="stamp", style={"marginLeft": "8px"}),
        html.Div(
            dash_table.DataTable(
                id="tbl",
                page_size=100,
                sort_action="native",
                style_table={"width": "90vw"},
                style_cell={"textAlign": "left", "padding": "6px",
                            "whiteSpace": "normal"},
                columns=[
                    {"name": "Job ID",   "id": "job_number"},
                    {"name": "Title",    "id": "title"},
                    {"name": "Team",     "id": "team"},
                    {"name": "Location", "id": "loc"},
                    {"name": "Posted",   "id": "posted"},
                    {"name": "URL",      "id": "url",
                     "presentation": "markdown"},
                ],
                data=load_df().to_dict("records"),
            ),
            style={"display": "flex", "justifyContent": "center"},
        ),
    ],
    style={"textAlign": "center", "margin": "2rem auto"},
)

# ── refresh callback ────────────────────────────────────────
@app.callback(
    Output("tbl", "data"),
    Output("stamp", "children"),
    Input("refresh", "n_clicks"),
    prevent_initial_call=True,
)
def run_spider(_):
    subprocess.run(SPIDER, cwd=ROOT)
    stamp = f"Last updated {pd.Timestamp.utcnow():%Y-%m-%d %H:%M UTC}"
    return load_df().to_dict("records"), stamp

# ── entry point ─────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=8050)
