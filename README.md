# Water Purification Predictor 

A user inputs three sensor readings — Dissolved Oxygen (DO), Chemical Oxygen Demand (COD), and the number of recirculation cycles already completed. The app then connects to a Flask backend (/predict) to calculate how many purification cycles are needed and how many remain.
The results are displayed through four rich visualizations: a radar chart comparing current parameters against targets, a doughnut chart showing recirculation progress, a gauge chart for overall water quality score, and progress bars showing whether DO and COD levels are within safe ranges.
It also calculates a quality score (0–100%) based on how close the readings are to ideal values, labeling water as Good, Moderate, or Poor with color-coded indicators.
The frontend is built in pure HTML, CSS, and JavaScript using Chart.js for all the visualizations, with a clean dark glassmorphism UI design.
