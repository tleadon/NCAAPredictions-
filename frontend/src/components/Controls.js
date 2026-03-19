import React from 'react';

const PRESETS = [
  { label: 'Chalk', value: 0.0, desc: 'Favorites win' },
  { label: 'Mild', value: 0.10, desc: 'A few upsets' },
  { label: 'Normal', value: 0.20, desc: 'Typical tourney' },
  { label: 'Chaos', value: 0.40, desc: 'Upsets galore' },
  { label: 'Madness', value: 0.70, desc: 'Pure madness' },
];

function Controls({ upsetFactor, setUpsetFactor, onGenerate, loading }) {
  return (
    <div className="controls">
      <div className="slider-group">
        <label>Upset Factor</label>
        <input
          type="range"
          min="0"
          max="1"
          step="0.05"
          value={upsetFactor}
          onChange={(e) => setUpsetFactor(parseFloat(e.target.value))}
        />
        <div className="slider-value">
          {(upsetFactor * 100).toFixed(0)}% &mdash;{' '}
          {upsetFactor <= 0.05
            ? 'Chalk'
            : upsetFactor <= 0.15
            ? 'Mild upsets'
            : upsetFactor <= 0.30
            ? 'Typical'
            : upsetFactor <= 0.50
            ? 'Chaotic'
            : 'Pure Madness'}
        </div>
        <div className="presets">
          {PRESETS.map((p) => (
            <button
              key={p.label}
              className={`preset-btn ${Math.abs(upsetFactor - p.value) < 0.01 ? 'active' : ''}`}
              onClick={() => setUpsetFactor(p.value)}
              title={p.desc}
            >
              {p.label}
            </button>
          ))}
        </div>
      </div>

      <button
        className="generate-btn"
        onClick={onGenerate}
        disabled={loading}
      >
        {loading ? 'Simulating...' : 'Generate Bracket'}
      </button>
    </div>
  );
}

export default Controls;
