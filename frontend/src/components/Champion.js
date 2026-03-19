import React from 'react';

function Champion({ champion, seed, championship, finalFour }) {
  return (
    <div className="champion-section">
      <h2>Predicted National Champion</h2>
      <div className="champion-name">{champion}</div>
      <div className="champion-seed">#{seed} Seed</div>

      {finalFour && (
        <div className="final-four-summary">
          {finalFour.games.map((game, i) => (
            <div key={i} className="ff-game">
              <div className="ff-label">{game.label || 'Semifinal'}</div>
              <span className="ff-winner">({game.winner_seed}) {game.winner}</span>
              {' def. '}
              <span className="ff-loser">
                ({game.team1 === game.winner ? game.seed2 : game.seed1}){' '}
                {game.team1 === game.winner ? game.team2 : game.team1}
              </span>
            </div>
          ))}
        </div>
      )}

      {championship && (
        <div className="final-four-summary">
          <div className="ff-game">
            <div className="ff-label">Championship</div>
            <span className="ff-winner">
              ({championship.games[0].winner_seed}) {championship.games[0].winner}
            </span>
            {' def. '}
            <span className="ff-loser">
              ({championship.games[0].team1 === championship.games[0].winner
                ? championship.games[0].seed2
                : championship.games[0].seed1}){' '}
              {championship.games[0].team1 === championship.games[0].winner
                ? championship.games[0].team2
                : championship.games[0].team1}
            </span>
            <div className="slider-value">
              {championship.games[0].confidence}% confidence
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default Champion;
