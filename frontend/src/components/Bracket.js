import React from 'react';

function Game({ game }) {
  const conf = game.confidence;
  const confClass = conf >= 65 ? 'confidence-high' : conf >= 50 ? 'confidence-med' : 'confidence-low';

  return (
    <div className="game">
      <div className="game-teams">
        <div className={`team-row ${game.winner === game.team1 ? 'winner' : 'loser'}`}>
          <span className="seed">{game.seed1}</span>
          <span className="team-name">{game.team1}</span>
        </div>
        <div className={`team-row ${game.winner === game.team2 ? 'winner' : 'loser'}`}>
          <span className="seed">{game.seed2}</span>
          <span className="team-name">{game.team2}</span>
        </div>
      </div>
      <div className={`confidence-bar ${confClass}`} title={`${conf}% confidence`} />
    </div>
  );
}

function RegionBracket({ regionName, regionData }) {
  return (
    <div className={`region-card region-${regionName}`}>
      <div className="region-title">{regionName} Region</div>

      {regionData.rounds.map((round, ri) => (
        <div key={ri} className="round">
          <div className="round-name">{round.name}</div>
          <div className="games">
            {round.games.map((game, gi) => (
              <Game key={gi} game={game} />
            ))}
          </div>
        </div>
      ))}

      <div className="region-winner">
        <div className="region-winner-label">Region Winner</div>
        <div className="region-winner-name">
          ({regionData.winner_seed}) {regionData.winner}
        </div>
      </div>
    </div>
  );
}

function Bracket({ prediction }) {
  if (!prediction) return null;

  const regionOrder = ['East', 'West', 'South', 'Midwest'];

  return (
    <div className="bracket-container">
      {regionOrder.map((name) => (
        <RegionBracket
          key={name}
          regionName={name}
          regionData={prediction.regions[name]}
        />
      ))}
    </div>
  );
}

export default Bracket;
