const canvas = document.getElementById("carrefour");
const ctx = canvas.getContext("2d");

const cycleSpan = document.getElementById("cycle");
const phaseSpan = document.getElementById("phase");
const prioSpan = document.getElementById("prio");
const lanesTableBody = document.getElementById("lanesTableBody");

const btnPlayPause = document.getElementById("btnPlayPause");
const btnStep = document.getElementById("btnStep");
const speedRange = document.getElementById("speedRange");
const speedLabel = document.getElementById("speedLabel");

const API_URL = "http://127.0.0.1:5000/state";

let paused = false;
let stepOnce = false;
let speedFactor = 1;

// --- voitures dans chaque direction ---
const cars = {
    N: [],
    S: [],
    E: [],
    W: []
};

// --- positions de spawn ---
const spawn = {
    N: { x: 300, y: 530 },
    S: { x: 300, y: -30 },
    E: { x: -30, y: 300 },
    W: { x: 630, y: 300 }
};

// --- directions de déplacement ---
const directionVector = {
    N: { dx: 0, dy: -1 },
    S: { dx: 0, dy: 1 },
    E: { dx: 1, dy: 0 },
    W: { dx: -1, dy: 0 }
};

// --- zones d'arrêt avant le carrefour ---
const stopZone = {
    N: 320,
    S: 180,
    E: 380,
    W: 220
};

function roundRect(x, y, w, h, r, fill) {
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.lineTo(x + w - r, y);
    ctx.quadraticCurveTo(x + w, y, x + w, y + r);
    ctx.lineTo(x + w, y + h - r);
    ctx.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
    ctx.lineTo(x + r, y + h);
    ctx.quadraticCurveTo(x, y + h, x, y + h - r);
    ctx.lineTo(x, y + r);
    ctx.quadraticCurveTo(x, y, x + r, y);
    ctx.fillStyle = fill;
    ctx.fill();
}

function drawRoads() {
    ctx.fillStyle = "#14191f";
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    roundRect(260, 0, 80, 500, 10, "#3b3f46");
    roundRect(0, 210, 700, 80, 10, "#3b3f46");
}

function drawLight(x, y, color) {
    roundRect(x - 15, y - 45, 30, 90, 8, "#0c0d11");

    const lights = {
        red: color === "RED" ? "#ff3b3b" : "#442323",
        orange: color === "ORANGE" ? "#ffb82a" : "#443a20",
        green: color === "GREEN" ? "#2aff5c" : "#184420"
    };

    roundRect(x - 8, y - 28, 16, 16, 4, lights.red);
    roundRect(x - 8, y - 6, 16, 16, 4, lights.orange);
    roundRect(x - 8, y + 16, 16, 16, 4, lights.green);
}

function drawCar(x, y) {
    roundRect(x - 10, y - 6, 20, 12, 3, "#00e5ff");
}

function updateCars(state, dt) {
    const carSpeed = 50 * dt * speedFactor; // vitesse basse et visible

    for (let dir of ["N", "S", "E", "W"]) {
        const vect = directionVector[dir];
        const list = cars[dir];
        const maxCars = state.voies[dir].nb;

        while (list.length < maxCars) {
            list.push({
                x: spawn[dir].x,
                y: spawn[dir].y
            });
        }
        while (list.length > maxCars) {
            list.pop();
        }

        for (let car of list) {
            const stop = stopZone[dir];
            let canMove = true;

            if (state.voies[dir].feu !== "GREEN") {
                if (dir === "N" && car.y <= stop) canMove = false;
                if (dir === "S" && car.y >= stop) canMove = false;
                if (dir === "E" && car.x >= stop) canMove = false;
                if (dir === "W" && car.x <= stop) canMove = false;
            }

            if (canMove) {
                car.x += vect.dx * carSpeed;
                car.y += vect.dy * carSpeed;
            }
        }
    }
}

function drawScene(state) {
    drawRoads();

    drawLight(300, 180, state.voies.N.feu);
    drawLight(300, 320, state.voies.S.feu);
    drawLight(420, 250, state.voies.E.feu);
    drawLight(180, 250, state.voies.W.feu);

    for (let dir of ["N", "S", "E", "W"]) {
        for (let c of cars[dir]) {
            drawCar(c.x, c.y);
        }
    }
}

let lastTime = 0;

async function loop(t) {
    const dt = (t - lastTime) / 1000;
    lastTime = t;

    if (!paused || stepOnce) {
        const req = await fetch(API_URL);
        const state = await req.json();

        cycleSpan.textContent = state.cycle;
        phaseSpan.textContent = state.phase;
        prioSpan.textContent = state.prioritaire;

        updateCars(state, dt);
        drawScene(state);
        stepOnce = false;
    }

    requestAnimationFrame(loop);
}

btnPlayPause.onclick = () => {
    paused = !paused;
    btnPlayPause.textContent = paused ? "▶ Reprendre" : "⏸ Pause";
};

btnStep.onclick = () => {
    if (paused) stepOnce = true;
};

speedRange.oninput = () => {
    speedFactor = parseFloat(speedRange.value);
    speedLabel.textContent = speedFactor + "x";
};

requestAnimationFrame(loop);
