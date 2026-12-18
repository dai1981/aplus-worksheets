<?php
/* Learning games with a ranking (api/game.php saves the scores; the route of the ranking page checks this list).
   game => [direction (1: higher is better, -1: lower is better), highest score, mode pattern] */
function gm_games() {
    return array(
        'math-sprint'      => array(1, 400, '/^[0-4]\.[0-2]$/'),
        'world-map-quiz'   => array(1, 999, '/^[qf]\.(world|af|am|as|eu|oc)$/'),
        'fraction-compare' => array(1, 999, '/^0$/'),
        'coordinate-game'  => array(1, 999, '/^[01]$/'),
        'number-line-game' => array(1, 1000, '/^[0-3]$/'),
        'angle-estimate'   => array(1, 1000, '/^[01]$/'),
        'memory-game'      => array(-1, 400, '/^[01]\.(12|16|20)$/'),
        'sliding-puzzle'   => array(-1, 9999, '/^[34]$/'),
        'tower-of-hanoi'   => array(-1, 9999, '/^[3-8]$/'),
        'pattern-memory'   => array(1, 300, '/^0$/'),
        'code-breaker'     => array(-1, 10, '/^[01]$/'),
        'number-guess'     => array(-1, 999, '/^(100|1000)$/'),
        '2048-game'        => array(1, 9999999, '/^0$/'),
        'nonogram'         => array(-1, 99999, '/^(5|10)$/'),
        'minesweeper'      => array(-1, 99999, '/^[0-2]$/'),
        'lights-out'       => array(-1, 9999, '/^[0-2]$/'),
        'make-ten'         => array(1, 300, '/^(10|20|100)$/'),
        'time-sense'       => array(-1, 9999, '/^10$/'),
        'equation-sprint'  => array(1, 300, '/^[0-2]$/'),
    );
}
/* the counts keep 2048 scores in buckets of 4 (gm_hist.b); every other game keeps the score itself */
function gm_unit($g) { return $g === '2048-game' ? 4 : 1; }
