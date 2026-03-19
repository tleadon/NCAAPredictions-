import React, { useState, useCallback } from 'react';
import './App.css';
import Bracket from './components/Bracket';
import Controls from './components/Controls';
import Champion from './components/Champion';

function App() {
  const [prediction, setPrediction] = useState(null);
  const [loading, setLoading] = useState(false);
  const [upsetFactor, setUpsetFactor] = useState(0.15);

  const generatePrediction = useCallback(async () => {
    setLoading(true);
    try {
      const res = await fetch(
        `http://localhost:5000/api/predict?upset_factor=${upsetFactor}`
      );
      const data = await res.json();
      setPrediction(data);
    } catch (err) {
      console.error('Failed to fetch prediction:', err);
    } finally {
      setLoading(false);
    }
  }, [upsetFactor]);

  return (
    <div className="App">
      <header className="App-header">
        <h1>March Madness 2026 Bracket Predictor</h1>
        <p className="subtitle">NCAA Men's Division I Tournament</p>
      </header>

      <Controls
        upsetFactor={upsetFactor}
        setUpsetFactor={setUpsetFactor}
        onGenerate={generatePrediction}
        loading={loading}
      />

      {prediction && (
        <>
          <Champion
            champion={prediction.champion}
            seed={prediction.champion_seed}
            championship={prediction.championship}
            finalFour={prediction.final_four}
          />
          <Bracket prediction={prediction} />
        </>
      )}
    </div>
  );
}

export default App;
