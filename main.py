import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="에임 트레이너",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 AIM TRAINER")
st.write("1분 동안 나타나는 타겟을 최대한 빨리 클릭하세요!")

components.html("""
<!DOCTYPE html>
<html>
<head>
<style>

body {
    margin: 0;
    background-color: #111;
    color: white;
    font-family: Arial, sans-serif;
    overflow: hidden;
}

#game {
    width: 100%;
    height: 650px;
    background: #222;
    position: relative;
    border: 2px solid white;
    overflow: hidden;
}

.target {
    width: 45px;
    height: 45px;
    background: red;
    border-radius: 50%;
    position: absolute;
    cursor: crosshair;
    border: 4px solid white;
}

#info {
    text-align: center;
    font-size: 25px;
    margin-bottom: 15px;
}

button {
    padding: 12px 25px;
    font-size: 20px;
    cursor: pointer;
}

#result {
    text-align: center;
    font-size: 30px;
    margin-top: 20px;
}

</style>
</head>

<body>

<div id="info">
    ⏱ 남은 시간: <span id="time">60</span>초
</div>

<div style="text-align:center; margin-bottom:15px;">
    <button onclick="startGame()">게임 시작</button>
</div>

<div id="game"></div>

<div id="result"></div>

<script>

let game = document.getElementById("game");
let timeDisplay = document.getElementById("time");
let result = document.getElementById("result");

let time = 60;
let gameRunning = false;

let reactionTimes = [];
let targetTimes = [];

function randomPosition(target) {

    let maxX = game.clientWidth - 55;
    let maxY = game.clientHeight - 55;

    let x = Math.random() * maxX;
    let y = Math.random() * maxY;

    target.style.left = x + "px";
    target.style.top = y + "px";
}


function createTargets() {

    if (!gameRunning) return;

    // 한 번에 생성되는 타겟 개수
    let amount = Math.floor(Math.random() * 4) + 3;

    for (let i = 0; i < amount; i++) {

        let target = document.createElement("div");

        target.className = "target";

        randomPosition(target);

        let createdTime = Date.now();

        target.addEventListener("click", function() {

            let reaction = Date.now() - createdTime;

            reactionTimes.push(reaction);

            target.remove();

            // 클릭하면 잠시 후 새로운 타겟 생성
            setTimeout(createTargets, 300);

        });

        game.appendChild(target);
    }
}


function startGame() {

    game.innerHTML = "";

    reactionTimes = [];

    time = 60;

    gameRunning = true;

    result.innerHTML = "";

    timeDisplay.innerText = time;

    createTargets();

    let timer = setInterval(function() {

        time--;

        timeDisplay.innerText = time;

        if (time <= 0) {

            clearInterval(timer);

            gameRunning = false;

            let targets = document.querySelectorAll(".target");

            targets.forEach(function(target) {
                target.remove();
            });

            if (reactionTimes.length > 0) {

                let total = 0;

                for (let i = 0; i < reactionTimes.length; i++) {
                    total += reactionTimes[i];
                }

                let average = Math.round(
                    total / reactionTimes.length
                );

                result.innerHTML =
                "⚡ 평균 반응속도: " +
                average +
                " ms";

            } else {

                result.innerHTML =
                "타겟을 하나도 클릭하지 못했습니다 😭";

            }

        }

    }, 1000);

}

</script>

</body>
</html>
""", height=750)
