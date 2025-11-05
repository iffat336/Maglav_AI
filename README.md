# 🌾 Wheat Yield Optimization Using Magnetic Levitation & Machine Learning

This project explores how **Magnetic Levitation (MagLev) stress conditioning** could influence **wheat crop yield**, using **real global wheat yield datasets** combined with a novel **MagLev simulation experiment framework**.  

The model integrates both traditional agronomic factors and MagLev treatment parameters to analyze potential crop performance improvements under controlled stress modulation techniques.

---

## 🚀 Project Highlights

| Component | Description |
|---------|-------------|
| **Crop Studied** | Wheat (Global production dataset) |
| **Core Technique** | Magnetic Levitation Stress Conditioning Simulation |
| **Modeling Approach** | Random Forest Regression + Feature Impact Analysis |
| **Goal** | Assess how MagLev exposure levels may influence wheat yield performance |

---

## 📂 Dataset Sources

We used **real wheat yield data** from:
- **Our World in Data** (Global wheat production statistics)
- **FAOSTAT** (Country-level agricultural yield records)
- Synthetic simulation values were added for **MagLev parameters** (Exposure duration, EM field strength) for experimental modeling.

---

## 🧠 Methodology

1. **Data Collection & Cleaning**
2. **Feature Engineering**
   - Standard agronomic predictors (Yield/ha, year trends)
   - MagLev treatment variables (simulated for experimental design)
3. **Model Training**
   - Random Forest Regressor
4. **Model Evaluation**
   - R² Score
   - Error Distribution Plot
5. **Visualization & Interpretation**
   - Feature importance ranking
   - Yield impact curves under MagLev exposure scenarios

---

## 📊 Key Results

- The model successfully learned combined influences of traditional agronomic factors and MagLev simulation variables.
- Feature importance indicates **potential measurable response patterns** to MagLev conditioning.
- Supports future **real greenhouse or lab validation experiments**.

> The simulation results demonstrate **research feasibility**, but **require real experimental validation for publication-level evidence.**

---

## 🔬 Next Steps (Research Extension)

| Task | Purpose |
|------|---------|
| Replace simulated MagLev variables with **actual experiment data** | Validation & publication |
| Add climate + soil covariates (NOAA + NASA) | Improve accuracy & generalizability |
| Run spatial yield prediction models | For precision agriculture mapping |
| Prepare manuscript for **journal submission** | High-value academic output |

---

## 🖥️ Project Structure

├── wheat_maglev_yield.ipynb # Main analysis notebook
├── data/ # Raw & processed datasets
├── results/ # Model outputs & graphs
├── README.md # Project documentation
└── requirements.txt # Python dependencies

---

## 💻 Installation & Usage

```bash
# Clone repository
git clone https://github.com/your-username/wheat-maglev-yield.git
cd wheat-maglev-yield

# Install dependencies
pip install -r requirements.txt

# Run notebook
jupyter notebook wheat_maglev_yield.ipynb
🤝 Contribution & Collaboration

This research project is open for collaboration, especially with:

Plant Breeding & Genetics researchers

Controlled Environment / MagLev Lab teams

Data Science + ML researchers in agriculture

If you'd like to collaborate, contact:
📧 iffatnazir335@gmail.com
🏅 Author

Iffat Nazir
MS (Hons.) Plant Breeding & Genetics
Data Science & Agri-Tech Researcher
Pakistan
