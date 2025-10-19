/**
 * Interactive Gen Z-style gaming components for history lessons
 * Designed to appear below avatars during lessons
 */

class HistoryGames {
    constructor(containerId) {
        this.container = document.getElementById(containerId);
        this.currentGame = null;
        this.score = 0;
        this.level = 1;
        this.streak = 0;
        this.init();
    }

    init() {
        this.createGameContainer();
        this.bindEvents();
    }

    createGameContainer() {
        this.container.innerHTML = `
            <div id="history-games-wrapper" class="history-games-wrapper">
                <div class="game-header">
                    <div class="game-stats">
                        <span class="stat-item">
                            <i class="fas fa-trophy"></i>
                            <span id="score-display">${this.score}</span>
                        </span>
                        <span class="stat-item">
                            <i class="fas fa-level-up-alt"></i>
                            <span id="level-display">${this.level}</span>
                        </span>
                        <span class="stat-item">
                            <i class="fas fa-fire"></i>
                            <span id="streak-display">${this.streak}</span>
                        </span>
                    </div>
                    <button id="minimize-games" class="btn-minimize">
                        <i class="fas fa-chevron-down"></i>
                    </button>
                </div>
                <div id="games-content" class="games-content">
                    <div class="game-selector">
                        <h4>🎮 Интерактивные задания</h4>
                        <div class="game-grid">
                            <button class="game-btn" data-game="subway-quiz">
                                <i class="fas fa-subway"></i>
                                <span>Исторический раннер</span>
                                <small>Собирай факты на бегу!</small>
                            </button>
                            <button class="game-btn" data-game="memory-flip">
                                <i class="fas fa-clone"></i>
                                <span>Память эпох</span>
                                <small>Найди пары событий</small>
                            </button>
                            <button class="game-btn" data-game="timeline-battle">
                                <i class="fas fa-clock"></i>
                                <span>Битва времён</span>
                                <small>Расставь даты правильно</small>
                            </button>
                            <button class="game-btn" data-game="culture-match">
                                <i class="fas fa-palette"></i>
                                <span>Культурный микс</span>
                                <small>Соедини эпоху и артефакт</small>
                            </button>
                        </div>
                    </div>
                    <div id="game-area" class="game-area"></div>
                </div>
            </div>
        `;
    }

    bindEvents() {
        // Minimize/maximize games panel
        document.getElementById('minimize-games').addEventListener('click', () => {
            const content = document.getElementById('games-content');
            const btn = document.getElementById('minimize-games');
            content.classList.toggle('minimized');
            btn.innerHTML = content.classList.contains('minimized') 
                ? '<i class="fas fa-chevron-up"></i>' 
                : '<i class="fas fa-chevron-down"></i>';
        });

        // Game selection
        document.querySelectorAll('.game-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const gameType = e.currentTarget.dataset.game;
                this.startGame(gameType);
            });
        });
    }

    startGame(gameType) {
        const gameArea = document.getElementById('game-area');
        
        switch(gameType) {
            case 'subway-quiz':
                this.startSubwayQuiz(gameArea);
                break;
            case 'memory-flip':
                this.startMemoryGame(gameArea);
                break;
            case 'timeline-battle':
                this.startTimelineBattle(gameArea);
                break;
            case 'culture-match':
                this.startCultureMatch(gameArea);
                break;
        }
    }

    startSubwayQuiz(container) {
        container.innerHTML = `
            <div class="subway-quiz-game">
                <div class="game-title">
                    <h5>🚇 Исторический раннер</h5>
                    <p>Управляй персонажем и собирай правильные ответы!</p>
                </div>
                <div class="subway-track">
                    <div class="runner" id="runner">
                        <i class="fas fa-user-ninja"></i>
                    </div>
                    <div class="obstacles"></div>
                </div>
                <div class="question-panel">
                    <div id="current-question">Когда была основана Александрия?</div>
                    <div class="answer-options">
                        <div class="answer-lane" data-answer="wrong">356 г. до н.э.</div>
                        <div class="answer-lane" data-answer="correct">331 г. до н.э.</div>
                        <div class="answer-lane" data-answer="wrong">323 г. до н.э.</div>
                    </div>
                </div>
                <div class="game-controls">
                    <button id="start-runner" class="btn btn-success">Старт!</button>
                    <button id="pause-runner" class="btn btn-warning" disabled>Пауза</button>
                    <div class="runner-score">Очки: <span id="runner-score">0</span></div>
                </div>
            </div>
        `;

        this.initSubwayGame();
    }

    initSubwayGame() {
        let gameRunning = false;
        let currentLane = 1; // 0, 1, 2 for three lanes
        let gameSpeed = 2;
        let gameScore = 0;

        const runner = document.getElementById('runner');
        const startBtn = document.getElementById('start-runner');
        const pauseBtn = document.getElementById('pause-runner');
        const scoreDisplay = document.getElementById('runner-score');

        // Keyboard controls
        document.addEventListener('keydown', (e) => {
            if (!gameRunning) return;
            
            if (e.key === 'ArrowLeft' && currentLane > 0) {
                currentLane--;
                updateRunnerPosition();
            } else if (e.key === 'ArrowRight' && currentLane < 2) {
                currentLane++;
                updateRunnerPosition();
            }
        });

        function updateRunnerPosition() {
            runner.style.left = `${currentLane * 33.33}%`;
        }

        startBtn.addEventListener('click', () => {
            gameRunning = true;
            startBtn.disabled = true;
            pauseBtn.disabled = false;
            
            // Start game loop
            const gameInterval = setInterval(() => {
                if (!gameRunning) {
                    clearInterval(gameInterval);
                    return;
                }
                
                // Game logic here
                gameScore += 10;
                scoreDisplay.textContent = gameScore;
                this.updateScore(10);
            }, 1000);
        });

        pauseBtn.addEventListener('click', () => {
            gameRunning = false;
            startBtn.disabled = false;
            pauseBtn.disabled = true;
        });
    }

    startMemoryGame(container) {
        const historicalPairs = [
            { id: 1, content: "Александр Македонский", pair: "336-323 до н.э." },
            { id: 2, content: "Юлий Цезарь", pair: "100-44 до н.э." },
            { id: 3, content: "Клеопатра VII", pair: "69-30 до н.э." },
            { id: 4, content: "Октавиан Август", pair: "63 до н.э. - 14 н.э." },
            { id: 5, content: "Нерон", pair: "37-68 н.э." },
            { id: 6, content: "Трajan", pair: "53-117 н.э." }
        ];

        container.innerHTML = `
            <div class="memory-game">
                <div class="game-title">
                    <h5>🧠 Память эпох</h5>
                    <p>Найди пары: исторические личности и их годы жизни</p>
                </div>
                <div class="memory-board" id="memory-board"></div>
                <div class="memory-stats">
                    <div>Попытки: <span id="attempts">0</span></div>
                    <div>Найдено: <span id="found-pairs">0</span></div>
                    <button id="restart-memory" class="btn btn-secondary">Новая игра</button>
                </div>
            </div>
        `;

        this.initMemoryGame(historicalPairs);
    }

    initMemoryGame(pairs) {
        const board = document.getElementById('memory-board');
        const attemptsDisplay = document.getElementById('attempts');
        const foundDisplay = document.getElementById('found-pairs');
        
        let cards = [];
        let flippedCards = [];
        let attempts = 0;
        let foundPairs = 0;

        // Create card deck
        pairs.forEach(pair => {
            cards.push({ id: pair.id * 2 - 1, content: pair.content, pairId: pair.id });
            cards.push({ id: pair.id * 2, content: pair.pair, pairId: pair.id });
        });

        // Shuffle cards
        cards = cards.sort(() => Math.random() - 0.5);

        // Create board
        cards.forEach(card => {
            const cardElement = document.createElement('div');
            cardElement.className = 'memory-card';
            cardElement.dataset.cardId = card.id;
            cardElement.dataset.pairId = card.pairId;
            cardElement.innerHTML = `
                <div class="card-front">?</div>
                <div class="card-back">${card.content}</div>
            `;
            cardElement.addEventListener('click', () => flipCard(cardElement, card));
            board.appendChild(cardElement);
        });

        function flipCard(cardElement, card) {
            if (flippedCards.length >= 2 || cardElement.classList.contains('flipped')) return;

            cardElement.classList.add('flipped');
            flippedCards.push({ element: cardElement, card: card });

            if (flippedCards.length === 2) {
                attempts++;
                attemptsDisplay.textContent = attempts;

                setTimeout(() => {
                    if (flippedCards[0].card.pairId === flippedCards[1].card.pairId) {
                        // Match found
                        flippedCards.forEach(item => {
                            item.element.classList.add('matched');
                        });
                        foundPairs++;
                        foundDisplay.textContent = foundPairs;
                        
                        if (foundPairs === pairs.length) {
                            setTimeout(() => {
                                alert(`🎉 Поздравляем! Игра завершена за ${attempts} попыток!`);
                                this.updateScore(100);
                            }, 500);
                        }
                    } else {
                        // No match
                        flippedCards.forEach(item => {
                            item.element.classList.remove('flipped');
                        });
                    }
                    flippedCards = [];
                }, 1000);
            }
        }

        document.getElementById('restart-memory').addEventListener('click', () => {
            this.startMemoryGame(container);
        });
    }

    startTimelineBattle(container) {
        const timelineEvents = [
            { event: "Основание Рима", year: "753 до н.э.", order: 1 },
            { event: "Первые Олимпийские игры", year: "776 до н.э.", order: 2 },
            { event: "Реформы Солона в Афинах", year: "594 до н.э.", order: 3 },
            { event: "Правление Перикла", year: "461-429 до н.э.", order: 4 },
            { event: "Завоевания Александра Македонского", year: "336-323 до н.э.", order: 5 }
        ];

        container.innerHTML = `
            <div class="timeline-battle">
                <div class="game-title">
                    <h5>⚔️ Битва времён</h5>
                    <p>Расставь исторические события в правильном хронологическом порядке</p>
                </div>
                <div class="timeline-container">
                    <div class="events-pool" id="events-pool"></div>
                    <div class="timeline-slots" id="timeline-slots"></div>
                </div>
                <div class="timeline-controls">
                    <button id="check-timeline" class="btn btn-primary">Проверить</button>
                    <button id="reset-timeline" class="btn btn-secondary">Сброс</button>
                    <div class="timeline-score">Правильно: <span id="timeline-score">0</span>/${timelineEvents.length}</div>
                </div>
            </div>
        `;

        this.initTimelineGame(timelineEvents);
    }

    initTimelineGame(events) {
        const eventsPool = document.getElementById('events-pool');
        const timelineSlots = document.getElementById('timeline-slots');
        const checkBtn = document.getElementById('check-timeline');
        const resetBtn = document.getElementById('reset-timeline');
        const scoreDisplay = document.getElementById('timeline-score');

        // Shuffle events for random order
        const shuffledEvents = [...events].sort(() => Math.random() - 0.5);

        // Create event cards
        shuffledEvents.forEach(event => {
            const eventCard = document.createElement('div');
            eventCard.className = 'event-card';
            eventCard.draggable = true;
            eventCard.dataset.order = event.order;
            eventCard.innerHTML = `
                <div class="event-title">${event.event}</div>
                <div class="event-year">${event.year}</div>
            `;
            eventsPool.appendChild(eventCard);
        });

        // Create timeline slots
        for (let i = 1; i <= events.length; i++) {
            const slot = document.createElement('div');
            slot.className = 'timeline-slot';
            slot.dataset.position = i;
            slot.innerHTML = `<span class="slot-number">${i}</span>`;
            timelineSlots.appendChild(slot);
        }

        // Drag and drop functionality
        this.initDragAndDrop();

        checkBtn.addEventListener('click', () => {
            let correct = 0;
            const slots = document.querySelectorAll('.timeline-slot');
            
            slots.forEach((slot, index) => {
                const card = slot.querySelector('.event-card');
                if (card && parseInt(card.dataset.order) === index + 1) {
                    correct++;
                    slot.classList.add('correct');
                } else {
                    slot.classList.add('incorrect');
                }
            });

            scoreDisplay.textContent = correct;
            
            if (correct === events.length) {
                setTimeout(() => {
                    alert('🎉 Отлично! Все события расставлены правильно!');
                    this.updateScore(150);
                }, 500);
            }
        });

        resetBtn.addEventListener('click', () => {
            this.startTimelineBattle(container);
        });
    }

    initDragAndDrop() {
        let draggedElement = null;

        document.addEventListener('dragstart', (e) => {
            if (e.target.classList.contains('event-card')) {
                draggedElement = e.target;
                e.target.style.opacity = '0.5';
            }
        });

        document.addEventListener('dragend', (e) => {
            if (e.target.classList.contains('event-card')) {
                e.target.style.opacity = '';
            }
        });

        document.addEventListener('dragover', (e) => {
            e.preventDefault();
        });

        document.addEventListener('drop', (e) => {
            e.preventDefault();
            if (e.target.classList.contains('timeline-slot') && draggedElement) {
                // Remove card from previous location
                if (draggedElement.parentNode.classList.contains('timeline-slot')) {
                    draggedElement.parentNode.appendChild(draggedElement.parentNode.querySelector('.slot-number'));
                }
                
                // Add card to new slot
                e.target.appendChild(draggedElement);
                draggedElement = null;
            }
        });
    }

    startCultureMatch(container) {
        const cultureMatches = [
            { culture: "Древний Египет", artifact: "Пирамиды", image: "🏛️" },
            { culture: "Древняя Греция", artifact: "Парфенон", image: "🏛️" },
            { culture: "Древний Рим", artifact: "Колизей", image: "🏟️" },
            { culture: "Древний Китай", artifact: "Великая стена", image: "🏯" },
            { culture: "Древняя Индия", artifact: "Ступы", image: "🕌" }
        ];

        container.innerHTML = `
            <div class="culture-match">
                <div class="game-title">
                    <h5>🎨 Культурный микс</h5>
                    <p>Соедини цивилизации с их культурными достижениями</p>
                </div>
                <div class="match-area">
                    <div class="cultures-column" id="cultures-column"></div>
                    <div class="artifacts-column" id="artifacts-column"></div>
                </div>
                <div class="culture-controls">
                    <button id="check-matches" class="btn btn-primary">Проверить</button>
                    <button id="reset-matches" class="btn btn-secondary">Сброс</button>
                    <div class="culture-score">Правильно: <span id="culture-score">0</span>/${cultureMatches.length}</div>
                </div>
            </div>
        `;

        this.initCultureMatch(cultureMatches);
    }

    initCultureMatch(matches) {
        const culturesColumn = document.getElementById('cultures-column');
        const artifactsColumn = document.getElementById('artifacts-column');
        
        // Shuffle artifacts
        const shuffledArtifacts = [...matches].sort(() => Math.random() - 0.5);

        matches.forEach((match, index) => {
            const cultureItem = document.createElement('div');
            cultureItem.className = 'culture-item';
            cultureItem.dataset.id = index;
            cultureItem.innerHTML = `
                <div class="culture-name">${match.culture}</div>
                <div class="connection-point"></div>
            `;
            culturesColumn.appendChild(cultureItem);
        });

        shuffledArtifacts.forEach((match, index) => {
            const originalIndex = matches.findIndex(m => m.culture === match.culture);
            const artifactItem = document.createElement('div');
            artifactItem.className = 'artifact-item';
            artifactItem.dataset.id = originalIndex;
            artifactItem.innerHTML = `
                <div class="connection-point"></div>
                <div class="artifact-info">
                    <span class="artifact-icon">${match.image}</span>
                    <span class="artifact-name">${match.artifact}</span>
                </div>
            `;
            artifactsColumn.appendChild(artifactItem);
        });

        // Simple click-to-match system
        let selectedCulture = null;
        let connections = {};

        document.querySelectorAll('.culture-item').forEach(item => {
            item.addEventListener('click', () => {
                document.querySelectorAll('.culture-item').forEach(i => i.classList.remove('selected'));
                item.classList.add('selected');
                selectedCulture = item.dataset.id;
            });
        });

        document.querySelectorAll('.artifact-item').forEach(item => {
            item.addEventListener('click', () => {
                if (selectedCulture !== null) {
                    connections[selectedCulture] = item.dataset.id;
                    item.classList.add('connected');
                    document.querySelector(`[data-id="${selectedCulture}"]`).classList.add('connected');
                    selectedCulture = null;
                    document.querySelectorAll('.culture-item').forEach(i => i.classList.remove('selected'));
                }
            });
        });

        document.getElementById('check-matches').addEventListener('click', () => {
            let correct = 0;
            Object.keys(connections).forEach(cultureId => {
                if (connections[cultureId] === cultureId) {
                    correct++;
                }
            });

            document.getElementById('culture-score').textContent = correct;
            
            if (correct === matches.length) {
                setTimeout(() => {
                    alert('🎉 Превосходно! Все соответствия найдены!');
                    this.updateScore(120);
                }, 500);
            }
        });

        document.getElementById('reset-matches').addEventListener('click', () => {
            this.startCultureMatch(container);
        });
    }

    updateScore(points) {
        this.score += points;
        this.streak++;
        
        if (this.streak % 3 === 0) {
            this.level++;
        }

        document.getElementById('score-display').textContent = this.score;
        document.getElementById('level-display').textContent = this.level;
        document.getElementById('streak-display').textContent = this.streak;

        // Visual feedback
        this.showScoreAnimation(points);
    }

    showScoreAnimation(points) {
        const animation = document.createElement('div');
        animation.className = 'score-popup';
        animation.textContent = `+${points}`;
        animation.style.position = 'fixed';
        animation.style.top = '50%';
        animation.style.left = '50%';
        animation.style.transform = 'translate(-50%, -50%)';
        animation.style.color = '#28a745';
        animation.style.fontSize = '24px';
        animation.style.fontWeight = 'bold';
        animation.style.zIndex = '9999';
        animation.style.pointerEvents = 'none';

        document.body.appendChild(animation);

        setTimeout(() => {
            animation.style.transition = 'all 1s ease-out';
            animation.style.transform = 'translate(-50%, -150px)';
            animation.style.opacity = '0';
            
            setTimeout(() => {
                document.body.removeChild(animation);
            }, 1000);
        }, 100);
    }
}

// Initialize games when page loads
document.addEventListener('DOMContentLoaded', () => {
    // Only initialize if games container exists
    if (document.getElementById('interactive-games-container')) {
        window.historyGames = new HistoryGames('interactive-games-container');
    }
});