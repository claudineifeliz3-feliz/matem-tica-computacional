#!/usr/bin/env python3
"""
Análise Combinatória: Segurança e Possibilidades
Aplicativo educacional interativo — Matemática Discreta Turma 30+
"""

import os
import sys
import webbrowser
import tempfile

HTML_CONTENT = r"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Análise Combinatória — Segurança e Possibilidades</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@300;400;600;700&family=Syne:wght@400;600;700;800&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap');

  :root {
    --navy:   #060d18;
    --navy2:  #0b1728;
    --navy3:  #0f2040;
    --blue:   #0e4d8a;
    --cyan:   #00c8ff;
    --amber:  #f5a623;
    --amber2: #ff7c2a;
    --green:  #00e5a0;
    --red:    #ff3b5c;
    --purple: #a259ff;
    --white:  #e8f4ff;
    --muted:  #4a7fa5;
    --mono: 'JetBrains Mono', monospace;
    --sans: 'DM Sans', sans-serif;
    --display: 'Syne', sans-serif;
  }

  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

  html { scroll-behavior: smooth; }

  body {
    background: var(--navy);
    color: var(--white);
    font-family: var(--sans);
    overflow-x: hidden;
    min-height: 100vh;
  }

  body::before {
    content: '';
    position: fixed;
    inset: 0;
    background-image:
      linear-gradient(rgba(0,200,255,0.03) 1px, transparent 1px),
      linear-gradient(90deg, rgba(0,200,255,0.03) 1px, transparent 1px);
    background-size: 40px 40px;
    pointer-events: none;
    z-index: 0;
  }

  body::after {
    content: '';
    position: fixed;
    inset: 0;
    background: repeating-linear-gradient(
      0deg,
      transparent,
      transparent 2px,
      rgba(0,0,0,0.08) 2px,
      rgba(0,0,0,0.08) 4px
    );
    pointer-events: none;
    z-index: 0;
  }

  .container { position: relative; z-index: 1; max-width: 1200px; margin: 0 auto; padding: 0 24px; }

  nav {
    position: sticky;
    top: 0;
    z-index: 100;
    background: rgba(6,13,24,0.92);
    backdrop-filter: blur(16px);
    border-bottom: 1px solid rgba(0,200,255,0.12);
    padding: 0 24px;
  }

  .nav-inner {
    max-width: 1200px;
    margin: 0 auto;
    display: flex;
    align-items: center;
    justify-content: space-between;
    height: 56px;
  }

  .nav-logo {
    font-family: var(--mono);
    font-size: 13px;
    color: var(--cyan);
    letter-spacing: 0.1em;
    display: flex;
    align-items: center;
    gap: 8px;
  }

  .nav-logo .dot {
    width: 8px; height: 8px;
    border-radius: 50%;
    background: var(--green);
    animation: pulse-dot 2s ease-in-out infinite;
  }

  @keyframes pulse-dot {
    0%,100% { opacity: 1; box-shadow: 0 0 0 0 rgba(0,229,160,0.4); }
    50% { opacity: 0.6; box-shadow: 0 0 0 6px rgba(0,229,160,0); }
  }

  .nav-links {
    display: flex;
    gap: 4px;
    list-style: none;
  }

  .nav-links a {
    display: block;
    padding: 6px 14px;
    border-radius: 6px;
    font-size: 12px;
    font-family: var(--mono);
    color: var(--muted);
    text-decoration: none;
    transition: all 0.2s;
    letter-spacing: 0.05em;
  }

  .nav-links a:hover { color: var(--cyan); background: rgba(0,200,255,0.06); }

  .hero {
    min-height: 100vh;
    display: flex;
    align-items: center;
    position: relative;
    overflow: hidden;
    padding: 80px 24px 60px;
  }

  .hero-bg {
    position: absolute;
    inset: 0;
    overflow: hidden;
    pointer-events: none;
  }

  .hero-glow {
    position: absolute;
    border-radius: 50%;
    filter: blur(80px);
    opacity: 0.15;
  }

  .hero-glow-1 { width: 600px; height: 600px; background: var(--blue); top: -200px; right: -100px; }
  .hero-glow-2 { width: 400px; height: 400px; background: var(--amber); bottom: -100px; left: -50px; opacity: 0.08; }

  .particles { position: absolute; inset: 0; }

  .particle {
    position: absolute;
    width: 2px; height: 2px;
    border-radius: 50%;
    background: var(--cyan);
    opacity: 0;
    animation: float-particle linear infinite;
  }

  @keyframes float-particle {
    0% { transform: translateY(100vh) translateX(0); opacity: 0; }
    10% { opacity: 0.6; }
    90% { opacity: 0.3; }
    100% { transform: translateY(-20px) translateX(var(--drift)); opacity: 0; }
  }

  .hero-content { max-width: 1200px; margin: 0 auto; width: 100%; display: grid; grid-template-columns: 1fr 1fr; gap: 60px; align-items: center; }

  .hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 6px 14px;
    border: 1px solid rgba(0,200,255,0.3);
    border-radius: 99px;
    font-family: var(--mono);
    font-size: 11px;
    color: var(--cyan);
    letter-spacing: 0.1em;
    margin-bottom: 24px;
    background: rgba(0,200,255,0.05);
  }

  .hero-badge::before { content: '◈'; font-size: 10px; }

  h1 {
    font-family: var(--display);
    font-size: clamp(36px, 5vw, 64px);
    font-weight: 800;
    line-height: 1.08;
    letter-spacing: -0.02em;
    margin-bottom: 12px;
  }

  h1 .line-amber { color: var(--amber); display: block; }
  h1 .line-cyan  { color: var(--cyan);  display: block; }

  .hero-sub {
    font-size: 16px;
    color: rgba(232,244,255,0.6);
    line-height: 1.7;
    margin-bottom: 36px;
    max-width: 480px;
  }

  .hero-cta {
    display: flex;
    gap: 12px;
    flex-wrap: wrap;
  }

  .btn {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 12px 24px;
    border-radius: 8px;
    font-family: var(--mono);
    font-size: 13px;
    font-weight: 600;
    text-decoration: none;
    cursor: pointer;
    border: none;
    transition: all 0.2s;
    letter-spacing: 0.05em;
  }

  .btn-primary { background: var(--amber); color: var(--navy); }
  .btn-primary:hover { background: var(--amber2); transform: translateY(-2px); box-shadow: 0 8px 24px rgba(245,166,35,0.35); }

  .btn-ghost { background: transparent; color: var(--cyan); border: 1px solid rgba(0,200,255,0.3); }
  .btn-ghost:hover { background: rgba(0,200,255,0.08); border-color: var(--cyan); transform: translateY(-2px); }

  .hero-visual {
    display: flex;
    align-items: center;
    justify-content: center;
    position: relative;
    height: 420px;
  }

  .lock-ring {
    position: absolute;
    border-radius: 50%;
    border: 1px solid;
    animation: spin-ring linear infinite;
  }

  .ring-1 { width: 340px; height: 340px; border-color: rgba(0,200,255,0.1); animation-duration: 20s; }
  .ring-2 { width: 270px; height: 270px; border-color: rgba(0,200,255,0.15); animation-duration: 15s; animation-direction: reverse; }
  .ring-3 { width: 200px; height: 200px; border-color: rgba(245,166,35,0.15); animation-duration: 10s; }

  .ring-1::before, .ring-2::before, .ring-3::before {
    content: '';
    position: absolute;
    top: -3px; left: 50%;
    width: 6px; height: 6px;
    border-radius: 50%;
    transform: translateX(-50%);
  }
  .ring-1::before { background: var(--cyan); box-shadow: 0 0 8px var(--cyan); }
  .ring-2::before { background: var(--amber); box-shadow: 0 0 8px var(--amber); }
  .ring-3::before { background: var(--green); box-shadow: 0 0 8px var(--green); }

  @keyframes spin-ring { to { transform: rotate(360deg); } }

  .lock-center {
    position: relative;
    z-index: 2;
    width: 120px; height: 120px;
    background: var(--navy2);
    border: 1px solid rgba(0,200,255,0.3);
    border-radius: 20px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 48px;
    box-shadow: 0 0 40px rgba(0,200,255,0.1), inset 0 1px 0 rgba(255,255,255,0.05);
  }

  .lock-stats {
    position: absolute;
    font-family: var(--mono);
    font-size: 11px;
    color: var(--muted);
    line-height: 1.6;
    background: rgba(11,23,40,0.85);
    border: 1px solid rgba(0,200,255,0.1);
    border-radius: 8px;
    padding: 10px 14px;
    backdrop-filter: blur(8px);
  }

  .lock-stats-1 { top: 30px; left: 0; }
  .lock-stats-2 { bottom: 40px; right: 0; }
  .lock-stats span { color: var(--green); font-weight: 600; }

  section {
    padding: 80px 0;
    border-top: 1px solid rgba(0,200,255,0.06);
  }

  .section-label {
    font-family: var(--mono);
    font-size: 11px;
    letter-spacing: 0.15em;
    color: var(--cyan);
    margin-bottom: 12px;
    display: flex;
    align-items: center;
    gap: 10px;
  }

  .section-label::before { content: ''; width: 24px; height: 1px; background: var(--cyan); }

  h2 {
    font-family: var(--display);
    font-size: clamp(28px, 4vw, 42px);
    font-weight: 700;
    line-height: 1.15;
    letter-spacing: -0.02em;
    margin-bottom: 16px;
  }

  h2 em { font-style: normal; color: var(--amber); }

  .section-intro {
    font-size: 16px;
    color: rgba(232,244,255,0.6);
    line-height: 1.7;
    max-width: 580px;
    margin-bottom: 48px;
  }

  .cards-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
  .cards-2 { display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; }

  .card {
    background: var(--navy2);
    border: 1px solid rgba(0,200,255,0.1);
    border-radius: 16px;
    padding: 24px;
    position: relative;
    overflow: hidden;
    transition: all 0.3s;
  }

  .card:hover {
    border-color: rgba(0,200,255,0.3);
    transform: translateY(-4px);
    box-shadow: 0 16px 40px rgba(0,0,0,0.3);
  }

  .card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, transparent, var(--accent-color, var(--cyan)), transparent);
    opacity: 0;
    transition: opacity 0.3s;
  }

  .card:hover::before { opacity: 1; }

  .card-icon { font-size: 32px; margin-bottom: 16px; display: block; }
  .card-title { font-family: var(--display); font-size: 18px; font-weight: 700; margin-bottom: 8px; color: var(--white); }
  .card-desc { font-size: 14px; color: rgba(232,244,255,0.55); line-height: 1.6; }
  .card-accent { color: var(--accent-color, var(--cyan)); font-weight: 600; }

  .pfc-demo {
    background: var(--navy2);
    border: 1px solid rgba(0,200,255,0.12);
    border-radius: 20px;
    padding: 40px;
    margin-bottom: 40px;
  }

  .pfc-title {
    font-family: var(--mono);
    font-size: 12px;
    color: var(--muted);
    letter-spacing: 0.1em;
    margin-bottom: 28px;
    text-transform: uppercase;
  }

  .digit-slots {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
    margin-bottom: 28px;
  }

  .slot {
    width: 72px; height: 80px;
    border-radius: 12px;
    border: 1px solid rgba(0,200,255,0.25);
    background: var(--navy3);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 4px;
    transition: all 0.3s;
    position: relative;
    overflow: hidden;
  }

  .slot::before {
    content: '';
    position: absolute;
    inset: 0;
    background: linear-gradient(180deg, rgba(0,200,255,0.05) 0%, transparent 100%);
  }

  .slot-value { font-family: var(--mono); font-size: 14px; font-weight: 600; color: var(--cyan); }
  .slot-label { font-family: var(--mono); font-size: 9px; color: var(--muted); letter-spacing: 0.05em; }
  .mult-sign { font-family: var(--mono); font-size: 20px; font-weight: 700; color: var(--amber); opacity: 0.7; flex-shrink: 0; }

  .pfc-result {
    display: flex;
    align-items: flex-end;
    gap: 24px;
    padding-top: 20px;
    border-top: 1px solid rgba(0,200,255,0.08);
    flex-wrap: wrap;
  }

  .result-num { font-family: var(--mono); font-size: 36px; font-weight: 700; color: var(--green); line-height: 1; text-shadow: 0 0 20px rgba(0,229,160,0.3); }
  .result-label { font-size: 14px; color: var(--muted); line-height: 1.5; }
  .result-label strong { color: var(--white); display: block; }

  .calc-box {
    background: var(--navy2);
    border: 1px solid rgba(0,200,255,0.12);
    border-radius: 20px;
    padding: 32px;
    margin-bottom: 32px;
  }

  .calc-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 28px;
    gap: 12px;
  }

  .calc-title { font-family: var(--display); font-size: 20px; font-weight: 700; }
  .calc-subtitle { font-size: 13px; color: var(--muted); font-family: var(--mono); }

  .toggles-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 12px;
    margin-bottom: 24px;
  }

  .toggle-card {
    border-radius: 12px;
    border: 1px solid rgba(255,255,255,0.08);
    padding: 16px;
    cursor: pointer;
    transition: all 0.25s;
    position: relative;
    overflow: hidden;
    user-select: none;
  }

  .toggle-card::after { content: ''; position: absolute; inset: 0; opacity: 0; transition: opacity 0.25s; }

  .toggle-card.nums    { --tc: var(--cyan);   --tc-bg: rgba(0,200,255,0.06); }
  .toggle-card.alpha   { --tc: var(--green);  --tc-bg: rgba(0,229,160,0.06); }
  .toggle-card.upper   { --tc: var(--cyan);   --tc-bg: rgba(0,200,255,0.06); }
  .toggle-card.special { --tc: var(--purple); --tc-bg: rgba(162,89,255,0.06); }

  .toggle-card.on { border-color: var(--tc); background: var(--tc-bg); }
  .toggle-card.on::after { background: radial-gradient(ellipse at top left, var(--tc-bg) 0%, transparent 70%); opacity: 1; }

  .tc-header { display: flex; align-items: center; justify-content: space-between; margin-bottom: 8px; }
  .tc-name { font-family: var(--mono); font-size: 12px; font-weight: 600; color: var(--white); }
  .tc-switch { width: 36px; height: 20px; border-radius: 10px; background: rgba(255,255,255,0.1); position: relative; transition: background 0.2s; }
  .toggle-card.on .tc-switch { background: var(--tc); }
  .tc-thumb { position: absolute; top: 2px; left: 2px; width: 16px; height: 16px; border-radius: 50%; background: white; transition: transform 0.2s; box-shadow: 0 1px 4px rgba(0,0,0,0.3); }
  .toggle-card.on .tc-thumb { transform: translateX(16px); }
  .tc-chars { font-family: var(--mono); font-size: 22px; font-weight: 700; color: var(--tc); line-height: 1; margin-bottom: 4px; }
  .tc-desc { font-size: 12px; color: var(--muted); }
  .tc-sample { font-family: var(--mono); font-size: 10px; color: var(--muted); margin-top: 8px; letter-spacing: 0.05em; }

  .slider-row {
    display: flex;
    align-items: center;
    gap: 16px;
    margin-bottom: 28px;
    background: var(--navy3);
    border-radius: 12px;
    padding: 16px 20px;
  }

  .slider-label { font-family: var(--mono); font-size: 12px; color: var(--muted); white-space: nowrap; }

  input[type=range] {
    -webkit-appearance: none;
    flex: 1;
    height: 4px;
    border-radius: 2px;
    background: rgba(0,200,255,0.15);
    outline: none;
    cursor: pointer;
  }

  input[type=range]::-webkit-slider-thumb {
    -webkit-appearance: none;
    width: 18px; height: 18px;
    border-radius: 50%;
    background: var(--amber);
    box-shadow: 0 0 8px rgba(245,166,35,0.5);
    cursor: pointer;
    transition: transform 0.15s;
  }

  input[type=range]::-webkit-slider-thumb:hover { transform: scale(1.2); }

  .slider-val { font-family: var(--mono); font-size: 18px; font-weight: 700; color: var(--amber); min-width: 28px; text-align: right; }

  .result-display {
    background: linear-gradient(135deg, rgba(0,200,255,0.04) 0%, rgba(162,89,255,0.04) 100%);
    border: 1px solid rgba(0,200,255,0.15);
    border-radius: 16px;
    padding: 28px;
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 24px;
  }

  .rd-metric { text-align: center; }

  .rd-value {
    font-family: var(--mono);
    font-size: clamp(18px, 3vw, 28px);
    font-weight: 700;
    line-height: 1;
    margin-bottom: 6px;
    transition: all 0.3s;
    word-break: break-all;
  }

  .rd-value.cyan   { color: var(--cyan);   text-shadow: 0 0 20px rgba(0,200,255,0.3); }
  .rd-value.amber  { color: var(--amber);  text-shadow: 0 0 20px rgba(245,166,35,0.3); }
  .rd-value.green  { color: var(--green);  text-shadow: 0 0 20px rgba(0,229,160,0.3); }
  .rd-value.red    { color: var(--red);    text-shadow: 0 0 20px rgba(255,59,92,0.3); }
  .rd-value.purple { color: var(--purple); text-shadow: 0 0 20px rgba(162,89,255,0.3); }

  .rd-label { font-size: 12px; color: var(--muted); font-family: var(--mono); }

  .pwd-display {
    background: var(--navy3);
    border: 1px solid rgba(0,200,255,0.15);
    border-radius: 12px;
    padding: 16px 20px;
    margin-top: 20px;
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
  }

  .pwd-char {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 36px; height: 44px;
    border-radius: 8px;
    font-family: var(--mono);
    font-size: 17px;
    font-weight: 700;
    border: 1px solid;
    transition: all 0.25s;
  }

  .pwd-char.num     { border-color: rgba(0,200,255,0.4); color: var(--cyan);   background: rgba(0,200,255,0.06); }
  .pwd-char.alpha   { border-color: rgba(0,229,160,0.4); color: var(--green);  background: rgba(0,229,160,0.06); }
  .pwd-char.special { border-color: rgba(162,89,255,0.4); color: var(--purple); background: rgba(162,89,255,0.08); }

  .pwd-refresh {
    margin-left: auto;
    background: transparent;
    border: 1px solid rgba(0,200,255,0.2);
    border-radius: 8px;
    padding: 8px 14px;
    color: var(--muted);
    font-family: var(--mono);
    font-size: 12px;
    cursor: pointer;
    transition: all 0.2s;
  }

  .pwd-refresh:hover { border-color: var(--cyan); color: var(--cyan); }

  .comp-table-wrap { overflow-x: auto; border-radius: 16px; border: 1px solid rgba(0,200,255,0.1); }

  .comp-table { width: 100%; border-collapse: collapse; font-size: 14px; }

  .comp-table th {
    background: rgba(11,23,40,0.8);
    padding: 14px 20px;
    text-align: left;
    font-family: var(--mono);
    font-size: 11px;
    letter-spacing: 0.1em;
    color: var(--muted);
    border-bottom: 1px solid rgba(0,200,255,0.08);
    white-space: nowrap;
  }

  .comp-table td { padding: 16px 20px; border-bottom: 1px solid rgba(0,200,255,0.06); vertical-align: middle; }
  .comp-table tr:last-child td { border-bottom: none; }
  .comp-table tr:hover td { background: rgba(0,200,255,0.03); }
  .comp-table tr.highlight-row td { background: rgba(0,229,160,0.03); }

  .danger-badge { color: var(--red); font-family: var(--mono); font-size: 13px; font-weight: 600; }
  .warn-badge   { color: var(--amber); font-family: var(--mono); font-size: 13px; font-weight: 600; }
  .ok-badge     { color: var(--cyan);  font-family: var(--mono); font-size: 13px; font-weight: 600; }
  .safe-badge   { color: var(--green); font-family: var(--mono); font-size: 13px; font-weight: 600; }

  .type-pill {
    display: inline-block;
    padding: 4px 12px;
    border-radius: 99px;
    font-family: var(--mono);
    font-size: 12px;
    font-weight: 600;
    border: 1px solid;
  }

  .pill-red    { color: var(--red);    border-color: rgba(255,59,92,0.3);    background: rgba(255,59,92,0.07);  }
  .pill-amber  { color: var(--amber);  border-color: rgba(245,166,35,0.3);   background: rgba(245,166,35,0.07); }
  .pill-cyan   { color: var(--cyan);   border-color: rgba(0,200,255,0.3);    background: rgba(0,200,255,0.07);  }
  .pill-green  { color: var(--green);  border-color: rgba(0,229,160,0.3);    background: rgba(0,229,160,0.07);  }
  .pill-purple { color: var(--purple); border-color: rgba(162,89,255,0.3);   background: rgba(162,89,255,0.07); }

  .combo-mono { font-family: var(--mono); font-size: 13px; }
  .bar-cell { min-width: 100px; }
  .bar-track { height: 6px; background: rgba(255,255,255,0.05); border-radius: 3px; overflow: hidden; margin-top: 4px; }
  .bar-fill { height: 100%; border-radius: 3px; transition: width 0.5s ease; }

  .bf-layout { display: grid; grid-template-columns: 1fr 1fr; gap: 24px; margin-bottom: 32px; }

  .bf-panel {
    background: var(--navy2);
    border: 1px solid rgba(0,200,255,0.1);
    border-radius: 16px;
    padding: 28px;
  }

  .bf-panel-title { font-family: var(--mono); font-size: 12px; color: var(--muted); letter-spacing: 0.1em; margin-bottom: 20px; text-transform: uppercase; }

  .progress-track { height: 10px; background: rgba(255,255,255,0.05); border-radius: 5px; overflow: hidden; margin-bottom: 12px; position: relative; }

  .progress-fill {
    height: 100%;
    border-radius: 5px;
    background: linear-gradient(90deg, var(--red), var(--amber));
    transition: width 0.3s;
    position: relative;
  }

  .progress-fill::after {
    content: '';
    position: absolute;
    right: 0; top: 0; bottom: 0;
    width: 20px;
    background: rgba(255,255,255,0.3);
    animation: shimmer 1.5s ease-in-out infinite;
  }

  @keyframes shimmer { 0%,100% { opacity: 0.3; } 50% { opacity: 0.8; } }

  .progress-label { display: flex; justify-content: space-between; font-family: var(--mono); font-size: 11px; color: var(--muted); margin-bottom: 20px; }

  .stat-row { display: flex; justify-content: space-between; align-items: center; padding: 10px 0; border-bottom: 1px solid rgba(0,200,255,0.06); font-size: 14px; }
  .stat-row:last-child { border-bottom: none; }
  .stat-key { color: var(--muted); }
  .stat-val { font-family: var(--mono); font-weight: 600; }

  .terminal {
    background: #03080f;
    border: 1px solid rgba(0,200,255,0.15);
    border-radius: 12px;
    padding: 16px;
    font-family: var(--mono);
    font-size: 12px;
    line-height: 1.7;
    max-height: 200px;
    overflow-y: auto;
  }

  .terminal::-webkit-scrollbar { width: 4px; }
  .terminal::-webkit-scrollbar-track { background: transparent; }
  .terminal::-webkit-scrollbar-thumb { background: rgba(0,200,255,0.2); border-radius: 2px; }

  .term-line { margin-bottom: 2px; }
  .term-prompt { color: var(--cyan); }
  .term-output { color: rgba(232,244,255,0.5); }
  .term-success { color: var(--green); }
  .term-fail { color: var(--red); }
  .term-info { color: var(--amber); }
  .term-cursor { display: inline-block; width: 8px; height: 14px; background: var(--cyan); animation: blink 1s step-end infinite; vertical-align: middle; }
  @keyframes blink { 50% { opacity: 0; } }

  .bf-controls { display: flex; gap: 10px; margin-bottom: 20px; flex-wrap: wrap; }

  .bf-btn {
    padding: 10px 20px;
    border-radius: 8px;
    border: 1px solid;
    font-family: var(--mono);
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.2s;
    letter-spacing: 0.05em;
  }

  .bf-start { background: rgba(0,229,160,0.1); border-color: rgba(0,229,160,0.4); color: var(--green); }
  .bf-start:hover { background: rgba(0,229,160,0.2); }
  .bf-stop  { background: rgba(255,59,92,0.1);  border-color: rgba(255,59,92,0.4);  color: var(--red); }
  .bf-stop:hover  { background: rgba(255,59,92,0.2); }
  .bf-reset { background: rgba(74,127,165,0.1); border-color: rgba(74,127,165,0.4); color: var(--muted); }
  .bf-reset:hover { background: rgba(74,127,165,0.2); color: var(--white); }

  .uuid-display {
    background: #03080f;
    border: 1px solid rgba(0,200,255,0.2);
    border-radius: 12px;
    padding: 20px 24px;
    font-family: var(--mono);
    font-size: 20px;
    font-weight: 600;
    letter-spacing: 0.08em;
    margin-bottom: 20px;
    display: flex;
    align-items: center;
    gap: 12px;
    flex-wrap: wrap;
  }

  .uuid-part { color: var(--cyan); }
  .uuid-dash { color: rgba(74,127,165,0.5); }

  .uuid-btn {
    margin-left: auto;
    padding: 8px 16px;
    border-radius: 8px;
    border: 1px solid rgba(0,200,255,0.2);
    background: transparent;
    color: var(--muted);
    font-family: var(--mono);
    font-size: 12px;
    cursor: pointer;
    transition: all 0.2s;
  }

  .uuid-btn:hover { border-color: var(--cyan); color: var(--cyan); }

  .gold-tip {
    background: linear-gradient(135deg, rgba(245,166,35,0.06) 0%, rgba(255,124,42,0.04) 100%);
    border: 1px solid rgba(245,166,35,0.25);
    border-radius: 20px;
    padding: 40px;
    position: relative;
    overflow: hidden;
  }

  .gold-tip::before { content: ''; position: absolute; top: 0; left: 0; right: 0; height: 2px; background: linear-gradient(90deg, transparent, var(--amber), transparent); }

  .gold-tip-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 6px 16px;
    background: rgba(245,166,35,0.12);
    border: 1px solid rgba(245,166,35,0.3);
    border-radius: 99px;
    font-family: var(--mono);
    font-size: 11px;
    color: var(--amber);
    letter-spacing: 0.1em;
    margin-bottom: 24px;
  }

  .gold-quote { font-family: var(--display); font-size: clamp(22px, 3.5vw, 36px); font-weight: 700; line-height: 1.2; margin-bottom: 8px; }
  .gold-quote em { font-style: normal; color: var(--amber); }

  .gold-tips-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin-top: 32px; }

  .gtip {
    background: rgba(6,13,24,0.6);
    border: 1px solid rgba(245,166,35,0.12);
    border-radius: 12px;
    padding: 20px;
    position: relative;
  }

  .gtip-num { font-family: var(--mono); font-size: 28px; font-weight: 700; color: rgba(245,166,35,0.25); line-height: 1; margin-bottom: 12px; }
  .gtip-title { font-weight: 600; font-size: 14px; margin-bottom: 6px; color: var(--amber); }
  .gtip-desc  { font-size: 13px; color: rgba(232,244,255,0.55); line-height: 1.6; }

  .reflection {
    background: var(--navy2);
    border: 1px solid rgba(0,200,255,0.1);
    border-radius: 20px;
    padding: 40px;
  }

  .reflection-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 24px; margin-top: 28px; }

  .ref-card {
    background: var(--navy3);
    border: 1px solid rgba(0,200,255,0.1);
    border-radius: 12px;
    padding: 24px;
  }

  .ref-icon { font-size: 28px; margin-bottom: 12px; display: block; }
  .ref-title { font-weight: 600; font-size: 15px; margin-bottom: 8px; }
  .ref-body { font-size: 13px; color: rgba(232,244,255,0.55); line-height: 1.6; }

  /* ══════════════════════════════════
     MALWARE SECTION — NEW STYLES
  ══════════════════════════════════ */

  .malware-hero {
    background: linear-gradient(135deg, rgba(255,59,92,0.06) 0%, rgba(162,89,255,0.04) 100%);
    border: 1px solid rgba(255,59,92,0.25);
    border-radius: 20px;
    padding: 40px;
    margin-bottom: 40px;
    position: relative;
    overflow: hidden;
  }

  .malware-hero::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, transparent, var(--red), var(--purple), transparent);
  }

  .malware-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 6px 16px;
    background: rgba(255,59,92,0.12);
    border: 1px solid rgba(255,59,92,0.35);
    border-radius: 99px;
    font-family: var(--mono);
    font-size: 11px;
    color: var(--red);
    letter-spacing: 0.1em;
    margin-bottom: 20px;
  }

  .malware-badge::before { content: '⚠'; margin-right: 2px; }

  .malware-title {
    font-family: var(--display);
    font-size: clamp(24px, 3.5vw, 40px);
    font-weight: 800;
    line-height: 1.1;
    margin-bottom: 16px;
  }

  .malware-title .red { color: var(--red); }
  .malware-title .purple { color: var(--purple); }

  .malware-intro {
    font-size: 15px;
    color: rgba(232,244,255,0.65);
    line-height: 1.75;
    max-width: 700px;
  }

  /* Redline card */
  .redline-card {
    background: var(--navy2);
    border: 1px solid rgba(255,59,92,0.2);
    border-radius: 20px;
    padding: 36px;
    margin-bottom: 32px;
    position: relative;
    overflow: hidden;
  }

  .redline-card::after {
    content: '';
    position: absolute;
    top: -80px; right: -80px;
    width: 300px; height: 300px;
    background: radial-gradient(circle, rgba(255,59,92,0.06) 0%, transparent 70%);
    pointer-events: none;
  }

  .redline-header {
    display: flex;
    align-items: flex-start;
    gap: 20px;
    margin-bottom: 28px;
    flex-wrap: wrap;
  }

  .redline-icon-box {
    width: 72px; height: 72px;
    border-radius: 16px;
    background: rgba(255,59,92,0.1);
    border: 1px solid rgba(255,59,92,0.3);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 32px;
    flex-shrink: 0;
    animation: pulse-red 3s ease-in-out infinite;
  }

  @keyframes pulse-red {
    0%,100% { box-shadow: 0 0 0 0 rgba(255,59,92,0); }
    50%      { box-shadow: 0 0 0 8px rgba(255,59,92,0.08); }
  }

  .redline-meta { flex: 1; }

  .redline-name {
    font-family: var(--display);
    font-size: 26px;
    font-weight: 800;
    color: var(--red);
    margin-bottom: 4px;
  }

  .redline-sub {
    font-family: var(--mono);
    font-size: 12px;
    color: var(--muted);
    letter-spacing: 0.08em;
    margin-bottom: 12px;
  }

  .redline-tags { display: flex; gap: 8px; flex-wrap: wrap; }

  .tag {
    padding: 3px 10px;
    border-radius: 99px;
    font-family: var(--mono);
    font-size: 11px;
    font-weight: 600;
    border: 1px solid;
  }

  .tag-red    { color: var(--red);    border-color: rgba(255,59,92,0.4);    background: rgba(255,59,92,0.08);  }
  .tag-purple { color: var(--purple); border-color: rgba(162,89,255,0.4);   background: rgba(162,89,255,0.08); }
  .tag-amber  { color: var(--amber);  border-color: rgba(245,166,35,0.4);   background: rgba(245,166,35,0.08); }
  .tag-muted  { color: var(--muted);  border-color: rgba(74,127,165,0.4);   background: rgba(74,127,165,0.08); }

  .redline-body {
    font-size: 14px;
    color: rgba(232,244,255,0.65);
    line-height: 1.75;
    margin-bottom: 28px;
  }

  .redline-body strong { color: var(--white); }

  /* Steal targets grid */
  .steal-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
    gap: 12px;
    margin-bottom: 28px;
  }

  .steal-item {
    background: rgba(255,59,92,0.05);
    border: 1px solid rgba(255,59,92,0.15);
    border-radius: 12px;
    padding: 16px;
    text-align: center;
    transition: all 0.25s;
  }

  .steal-item:hover {
    border-color: rgba(255,59,92,0.4);
    background: rgba(255,59,92,0.1);
    transform: translateY(-2px);
  }

  .steal-emoji { font-size: 28px; margin-bottom: 8px; display: block; }
  .steal-label { font-family: var(--mono); font-size: 12px; color: var(--white); font-weight: 600; margin-bottom: 4px; }
  .steal-desc  { font-size: 11px; color: var(--muted); line-height: 1.4; }

  /* Timeline */
  .timeline {
    position: relative;
    padding-left: 32px;
    margin-bottom: 32px;
  }

  .timeline::before {
    content: '';
    position: absolute;
    left: 7px; top: 8px; bottom: 8px;
    width: 2px;
    background: linear-gradient(180deg, var(--red), var(--purple), var(--amber));
    border-radius: 1px;
  }

  .tl-item {
    position: relative;
    margin-bottom: 24px;
  }

  .tl-item:last-child { margin-bottom: 0; }

  .tl-dot {
    position: absolute;
    left: -28px;
    top: 4px;
    width: 12px; height: 12px;
    border-radius: 50%;
    border: 2px solid var(--red);
    background: var(--navy);
  }

  .tl-dot.purple { border-color: var(--purple); }
  .tl-dot.amber  { border-color: var(--amber); }
  .tl-dot.green  { border-color: var(--green); }

  .tl-date {
    font-family: var(--mono);
    font-size: 11px;
    color: var(--muted);
    letter-spacing: 0.08em;
    margin-bottom: 4px;
  }

  .tl-title { font-weight: 700; font-size: 14px; color: var(--white); margin-bottom: 4px; }
  .tl-body  { font-size: 13px; color: rgba(232,244,255,0.55); line-height: 1.6; }

  /* Dropper section */
  .dropper-card {
    background: var(--navy2);
    border: 1px solid rgba(162,89,255,0.2);
    border-radius: 20px;
    padding: 36px;
    margin-bottom: 32px;
    position: relative;
    overflow: hidden;
  }

  .dropper-card::after {
    content: '';
    position: absolute;
    bottom: -80px; left: -80px;
    width: 300px; height: 300px;
    background: radial-gradient(circle, rgba(162,89,255,0.06) 0%, transparent 70%);
    pointer-events: none;
  }

  .dropper-header {
    display: flex;
    align-items: flex-start;
    gap: 20px;
    margin-bottom: 28px;
    flex-wrap: wrap;
  }

  .dropper-icon-box {
    width: 72px; height: 72px;
    border-radius: 16px;
    background: rgba(162,89,255,0.1);
    border: 1px solid rgba(162,89,255,0.3);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 32px;
    flex-shrink: 0;
  }

  .dropper-name {
    font-family: var(--display);
    font-size: 26px;
    font-weight: 800;
    color: var(--purple);
    margin-bottom: 4px;
  }

  .dropper-sub {
    font-family: var(--mono);
    font-size: 12px;
    color: var(--muted);
    letter-spacing: 0.08em;
    margin-bottom: 12px;
  }

  .dropper-body {
    font-size: 14px;
    color: rgba(232,244,255,0.65);
    line-height: 1.75;
    margin-bottom: 28px;
  }

  .dropper-body strong { color: var(--white); }

  /* Attack flow diagram */
  .attack-flow {
    background: var(--navy3);
    border: 1px solid rgba(162,89,255,0.15);
    border-radius: 16px;
    padding: 28px;
    margin-bottom: 24px;
  }

  .flow-title {
    font-family: var(--mono);
    font-size: 11px;
    color: var(--purple);
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 24px;
  }

  .flow-steps {
    display: flex;
    align-items: flex-start;
    gap: 8px;
    flex-wrap: wrap;
    justify-content: center;
  }

  .flow-step {
    background: rgba(11,23,40,0.8);
    border: 1px solid rgba(162,89,255,0.2);
    border-radius: 12px;
    padding: 16px 14px;
    text-align: center;
    min-width: 120px;
    flex: 1;
    max-width: 160px;
    position: relative;
    transition: all 0.25s;
  }

  .flow-step:hover {
    border-color: rgba(162,89,255,0.5);
    transform: translateY(-3px);
    box-shadow: 0 8px 24px rgba(162,89,255,0.1);
  }

  .flow-step-num {
    font-family: var(--mono);
    font-size: 10px;
    color: var(--purple);
    opacity: 0.6;
    margin-bottom: 8px;
  }

  .flow-step-icon { font-size: 24px; margin-bottom: 8px; display: block; }
  .flow-step-label { font-family: var(--mono); font-size: 11px; font-weight: 700; color: var(--white); margin-bottom: 4px; }
  .flow-step-desc { font-size: 11px; color: var(--muted); line-height: 1.4; }

  .flow-arrow {
    color: rgba(162,89,255,0.5);
    font-size: 20px;
    align-self: center;
    flex-shrink: 0;
    margin-top: -8px;
  }

  /* Stats highlight */
  .malware-stats {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 16px;
    margin-bottom: 32px;
  }

  .mstat {
    background: var(--navy2);
    border: 1px solid rgba(255,59,92,0.15);
    border-radius: 16px;
    padding: 24px;
    text-align: center;
    position: relative;
    overflow: hidden;
  }

  .mstat::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, transparent, var(--stat-color, var(--red)), transparent);
  }

  .mstat-value {
    font-family: var(--mono);
    font-size: 28px;
    font-weight: 800;
    color: var(--stat-color, var(--red));
    line-height: 1;
    margin-bottom: 8px;
    text-shadow: 0 0 20px var(--stat-glow, rgba(255,59,92,0.3));
  }

  .mstat-label { font-size: 12px; color: var(--muted); line-height: 1.4; }

  /* Protection box */
  .protection-box {
    background: linear-gradient(135deg, rgba(0,229,160,0.04) 0%, rgba(0,200,255,0.04) 100%);
    border: 1px solid rgba(0,229,160,0.2);
    border-radius: 20px;
    padding: 36px;
    position: relative;
    overflow: hidden;
  }

  .protection-box::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, transparent, var(--green), var(--cyan), transparent);
  }

  .protection-title {
    font-family: var(--display);
    font-size: 22px;
    font-weight: 700;
    color: var(--green);
    margin-bottom: 8px;
    display: flex;
    align-items: center;
    gap: 10px;
  }

  .protection-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 16px;
    margin-top: 24px;
  }

  .prot-item {
    background: rgba(6,13,24,0.6);
    border: 1px solid rgba(0,229,160,0.1);
    border-radius: 12px;
    padding: 20px;
    transition: all 0.25s;
  }

  .prot-item:hover {
    border-color: rgba(0,229,160,0.3);
    transform: translateY(-2px);
  }

  .prot-icon { font-size: 24px; margin-bottom: 10px; display: block; }
  .prot-title { font-weight: 700; font-size: 13px; color: var(--green); margin-bottom: 6px; }
  .prot-desc  { font-size: 12px; color: rgba(232,244,255,0.5); line-height: 1.6; }

  /* Accordion for interactive malware details */
  .accordion-item {
    background: var(--navy3);
    border: 1px solid rgba(255,59,92,0.12);
    border-radius: 12px;
    margin-bottom: 8px;
    overflow: hidden;
    transition: border-color 0.25s;
  }

  .accordion-item.open { border-color: rgba(255,59,92,0.3); }

  .accordion-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 16px 20px;
    cursor: pointer;
    user-select: none;
    transition: background 0.2s;
  }

  .accordion-header:hover { background: rgba(255,59,92,0.04); }

  .accordion-label {
    display: flex;
    align-items: center;
    gap: 12px;
    font-family: var(--mono);
    font-size: 13px;
    font-weight: 600;
    color: var(--white);
  }

  .accordion-icon { font-size: 18px; }

  .accordion-chevron {
    color: var(--muted);
    font-size: 16px;
    transition: transform 0.3s;
  }

  .accordion-item.open .accordion-chevron { transform: rotate(180deg); }

  .accordion-body {
    max-height: 0;
    overflow: hidden;
    transition: max-height 0.35s ease;
  }

  .accordion-item.open .accordion-body { max-height: 400px; }

  .accordion-content {
    padding: 0 20px 20px;
    font-size: 13px;
    color: rgba(232,244,255,0.6);
    line-height: 1.75;
    border-top: 1px solid rgba(255,59,92,0.08);
    padding-top: 16px;
  }

  .accordion-content strong { color: var(--white); }
  .accordion-content .highlight { color: var(--red); font-weight: 600; }
  .accordion-content .hl-purple { color: var(--purple); font-weight: 600; }
  .accordion-content .hl-amber  { color: var(--amber);  font-weight: 600; }

  footer {
    border-top: 1px solid rgba(0,200,255,0.06);
    padding: 32px 24px;
    text-align: center;
    font-family: var(--mono);
    font-size: 12px;
    color: var(--muted);
  }

  footer span { color: var(--cyan); }

  .fade-in {
    opacity: 0;
    transform: translateY(20px);
    transition: opacity 0.6s ease, transform 0.6s ease;
  }

  .fade-in.visible { opacity: 1; transform: translateY(0); }

  @media (max-width: 900px) {
    .hero-content { grid-template-columns: 1fr; }
    .hero-visual  { display: none; }
    .cards-3      { grid-template-columns: 1fr; }
    .bf-layout    { grid-template-columns: 1fr; }
    .gold-tips-grid   { grid-template-columns: 1fr; }
    .reflection-grid  { grid-template-columns: 1fr; }
    .result-display   { grid-template-columns: 1fr; }
    .flow-steps { flex-direction: column; align-items: center; }
    .flow-arrow { transform: rotate(90deg); }
  }

  @media (max-width: 600px) {
    .cards-2 { grid-template-columns: 1fr; }
    .nav-links { display: none; }
  }
</style>
</head>
<body>

<!-- ── NAV ── -->
<nav>
  <div class="nav-inner">
    <div class="nav-logo">
      <div class="dot"></div>
      MAT_DISCRETA // TEMA_02
    </div>
    <ul class="nav-links">
      <li><a href="#conceito">Conceito</a></li>
      <li><a href="#pfc">PFC</a></li>
      <li><a href="#calculadora">Calculadora</a></li>
      <li><a href="#comparativo">Comparativo</a></li>
      <li><a href="#forca-bruta">Força Bruta</a></li>
      <li><a href="#reflexao">Reflexão</a></li>
      <li><a href="#malware" style="color:var(--red)">Malware</a></li>
    </ul>
  </div>
</nav>

<!-- ── HERO ── -->
<section class="hero" id="home">
  <div class="hero-bg">
    <div class="hero-glow hero-glow-1"></div>
    <div class="hero-glow hero-glow-2"></div>
    <div class="particles" id="particles"></div>
  </div>

  <div class="hero-content container">
    <div>
      <div class="hero-badge">ANÁLISE COMBINATÓRIA</div>
      <h1>
        <span>Segurança</span>
        <span class="line-amber">e Possibi-</span>
        <span class="line-cyan">lidades</span>
      </h1>
      <p class="hero-sub">
        Por que adicionar um único caractere especial pode fazer um ataque de força bruta demorar <strong>séculos</strong>? A matemática por trás de toda senha bancária.
      </p>
      <div class="hero-cta">
        <a href="#calculadora" class="btn btn-primary">▶ Explorar Calculadora</a>
        <a href="#conceito" class="btn btn-ghost">◎ Ver Conceitos</a>
      </div>
    </div>

    <div class="hero-visual">
      <div class="lock-ring ring-1"></div>
      <div class="lock-ring ring-2"></div>
      <div class="lock-ring ring-3"></div>
      <div class="lock-center">🔐</div>

      <div class="lock-stats lock-stats-1">
        <div>Alfabeto: <span id="hero-alfa">10</span> chars</div>
        <div>Tamanho: <span id="hero-len">6</span> dígitos</div>
        <div>Comb.: <span id="hero-comb">1M</span></div>
      </div>

      <div class="lock-stats lock-stats-2">
        <div>Força bruta:</div>
        <div><span id="hero-tempo">~1 seg</span></div>
        <div style="color:var(--amber);">@1Bi/s</div>
      </div>
    </div>
  </div>
</section>

<!-- ── CONCEITO ── -->
<section id="conceito">
  <div class="container">
    <div class="fade-in">
      <div class="section-label">01 — CONCEITO</div>
      <h2>O que é <em>Análise Combinatória</em>?</h2>
      <p class="section-intro">
        É a arte de contar possibilidades sem listar uma a uma. Em segurança digital, determina exatamente quão difícil é quebrar uma senha.
      </p>
    </div>

    <div class="cards-3 fade-in">
      <div class="card" style="--accent-color: var(--cyan)">
        <span class="card-icon">🔑</span>
        <div class="card-title">Senhas Bancárias</div>
        <div class="card-desc">Cada dígito extra <span class="card-accent">multiplica</span> as combinações pelo tamanho do alfabeto. Não soma — multiplica!</div>
      </div>
      <div class="card" style="--accent-color: var(--purple)">
        <span class="card-icon">🔒</span>
        <div class="card-title">Criptografia</div>
        <div class="card-desc">Chaves de 256 bits = 2²⁵⁶ combinações. <span class="card-accent" style="color:var(--purple)">Mais combinações</span> do que átomos no universo observável.</div>
      </div>
      <div class="card" style="--accent-color: var(--green)">
        <span class="card-icon">🪪</span>
        <div class="card-title">Geração de IDs</div>
        <div class="card-desc">UUID tem 16³² combinações. Cada transação PIX recebe um ID <span class="card-accent" style="color:var(--green)">matematicamente único</span>.</div>
      </div>
    </div>
  </div>
</section>

<!-- ── PFC ── -->
<section id="pfc">
  <div class="container">
    <div class="fade-in">
      <div class="section-label">02 — PRINCÍPIO FUNDAMENTAL DA CONTAGEM</div>
      <h2>Multiplicando <em>Possibilidades</em></h2>
      <p class="section-intro">Se uma senha tem N posições e cada posição aceita K caracteres, o total de combinações é K^N.</p>
    </div>

    <div class="pfc-demo fade-in">
      <div class="pfc-title">EXEMPLO INTERATIVO — Senha de 6 dígitos numéricos (0 a 9)</div>
      <div class="digit-slots" id="pfc-slots"></div>
      <div class="pfc-result">
        <div>
          <div class="result-num" id="pfc-result-num">1.000.000</div>
          <div class="result-label"><strong>combinações possíveis</strong>10 × 10 × 10 × 10 × 10 × 10 = 10⁶</div>
        </div>
        <div style="margin-left: auto;">
          <div class="result-label" style="text-align:right">
            <strong style="color:var(--red)">Força bruta: ~1 segundo</strong>
            a 1 bilhão de tentativas/segundo
          </div>
        </div>
      </div>
    </div>

    <div class="cards-2 fade-in">
      <div class="card" style="--accent-color: var(--amber); padding: 28px;">
        <div class="card-title" style="margin-bottom:16px">📐 A Fórmula</div>
        <div style="font-family:var(--mono); font-size:22px; color:var(--amber); margin-bottom:12px; text-align:center">Total = K<sup>N</sup></div>
        <div class="card-desc" style="text-align:center">K = tamanho do alfabeto<br>N = comprimento da senha</div>
      </div>
      <div class="card" style="--accent-color: var(--green); padding: 28px;">
        <div class="card-title" style="margin-bottom:16px">💡 Por que multiplica?</div>
        <div class="card-desc">Cada posição é <strong style="color:var(--green)">independente</strong>. Para a posição 1 você tem K opções. Para cada uma dessas, a posição 2 oferece outras K opções. Logo: K × K × ... = K<sup>N</sup>.</div>
      </div>
    </div>
  </div>
</section>

<!-- ── CALCULADORA ── -->
<section id="calculadora">
  <div class="container">
    <div class="fade-in">
      <div class="section-label">03 — CALCULADORA INTERATIVA</div>
      <h2>Monte sua <em>Senha Ideal</em></h2>
      <p class="section-intro">
        Escolha os tipos de caracteres e o tamanho da senha. Veja em tempo real quantas combinações são geradas e quanto tempo levaria um ataque de força bruta.
      </p>
    </div>

    <div class="calc-box fade-in">
      <div class="calc-header">
        <div>
          <div class="calc-title">Configurar tipos de caracteres</div>
          <div class="calc-subtitle">// clique para ativar ou desativar</div>
        </div>
      </div>

      <div class="toggles-grid">
        <div class="toggle-card nums on" data-key="nums" onclick="toggleType('nums')">
          <div class="tc-header">
            <span class="tc-name">NÚMEROS</span>
            <div class="tc-switch"><div class="tc-thumb"></div></div>
          </div>
          <div class="tc-chars" id="tc-chars-nums">10</div>
          <div class="tc-desc">0 a 9</div>
          <div class="tc-sample">0 1 2 3 4 5 6 7 8 9</div>
        </div>

        <div class="toggle-card alpha" data-key="alpha" onclick="toggleType('alpha')">
          <div class="tc-header">
            <span class="tc-name">LETRAS MINÚSCULAS</span>
            <div class="tc-switch"><div class="tc-thumb"></div></div>
          </div>
          <div class="tc-chars" style="color:var(--green)" id="tc-chars-alpha">26</div>
          <div class="tc-desc">a a z</div>
          <div class="tc-sample">a b c ... x y z</div>
        </div>

        <div class="toggle-card upper" data-key="upper" onclick="toggleType('upper')">
          <div class="tc-header">
            <span class="tc-name">LETRAS MAIÚSCULAS</span>
            <div class="tc-switch"><div class="tc-thumb"></div></div>
          </div>
          <div class="tc-chars" style="color:var(--cyan)" id="tc-chars-upper">26</div>
          <div class="tc-desc">A a Z</div>
          <div class="tc-sample">A B C ... X Y Z</div>
        </div>

        <div class="toggle-card special" data-key="special" onclick="toggleType('special')">
          <div class="tc-header">
            <span class="tc-name">SÍMBOLOS</span>
            <div class="tc-switch"><div class="tc-thumb"></div></div>
          </div>
          <!-- BUG FIX: was hardcoded 32, now dynamic via id tc-chars-special -->
          <div class="tc-chars" id="tc-chars-special">32</div>
          <div class="tc-desc">Caracteres especiais</div>
          <div class="tc-sample">! @ # $ % &amp; * ( ) ...</div>
        </div>
      </div>

      <div class="slider-row">
        <span class="slider-label">TAMANHO DA SENHA</span>
        <input type="range" id="len-range" min="4" max="20" value="8" oninput="onSlider(this.value)">
        <span class="slider-val" id="len-display">8</span>
        <span class="slider-label" style="margin-left:8px">caracteres</span>
      </div>

      <div class="result-display" id="result-display">
        <div class="rd-metric">
          <div class="rd-value cyan" id="rd-alphabet">10</div>
          <div class="rd-label">chars no alfabeto</div>
        </div>
        <div class="rd-metric">
          <div class="rd-value amber" id="rd-combos">100M</div>
          <div class="rd-label">combinações (K^N)</div>
        </div>
        <div class="rd-metric">
          <div class="rd-value green" id="rd-time">&lt; 1s</div>
          <div class="rd-label">força bruta @1Bi/s</div>
        </div>
      </div>

      <div class="pwd-display" id="pwd-display">
        <button class="pwd-refresh" onclick="refreshPassword()">⟳ Nova senha</button>
      </div>
    </div>
  </div>
</section>

<!-- ── COMPARATIVO ── -->
<section id="comparativo">
  <div class="container">
    <div class="fade-in">
      <div class="section-label">04 — TABELA COMPARATIVA</div>
      <h2>O impacto de cada <em>tipo de caractere</em></h2>
      <p class="section-intro">Veja como o nível de segurança escala exponencialmente conforme adicionamos tipos de caracteres.</p>
    </div>

    <div class="comp-table-wrap fade-in">
      <table class="comp-table">
        <thead>
          <tr>
            <th>TIPO DE SENHA</th>
            <th>ALFABETO</th>
            <th>TAMANHO</th>
            <th>COMBINAÇÕES</th>
            <th>FORÇA BRUTA (1Bi/s)</th>
            <th>SEGURANÇA</th>
            <th>BARRA</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="type-pill pill-red">Só números</span></td>
            <td class="combo-mono">10</td>
            <td class="combo-mono">6</td>
            <td class="combo-mono">1.000.000</td>
            <td><span class="danger-badge">⚡ &lt; 1 segundo</span></td>
            <td><span class="danger-badge">⛔ CRÍTICO</span></td>
            <td class="bar-cell"><div class="bar-track"><div class="bar-fill" style="width:2%; background:var(--red)"></div></div></td>
          </tr>
          <tr>
            <td><span class="type-pill pill-red">Números + minúsc.</span></td>
            <td class="combo-mono">36</td>
            <td class="combo-mono">6</td>
            <td class="combo-mono">2.176.782.336</td>
            <td><span class="warn-badge">⏱ ~2 segundos</span></td>
            <td><span class="warn-badge">⚠ FRACO</span></td>
            <td class="bar-cell"><div class="bar-track"><div class="bar-fill" style="width:5%; background:var(--amber)"></div></div></td>
          </tr>
          <tr>
            <td><span class="type-pill pill-amber">Num + letras (a-Z)</span></td>
            <td class="combo-mono">62</td>
            <td class="combo-mono">8</td>
            <td class="combo-mono">2,18 × 10¹⁴</td>
            <td><span class="warn-badge">📅 ~2,5 dias</span></td>
            <td><span class="warn-badge">⚠ MODERADO</span></td>
            <td class="bar-cell"><div class="bar-track"><div class="bar-fill" style="width:28%; background:var(--amber)"></div></div></td>
          </tr>
          <tr>
            <td><span class="type-pill pill-cyan">+ Símbolos (!@#)</span></td>
            <td class="combo-mono">94</td>
            <td class="combo-mono">8</td>
            <td class="combo-mono">6,10 × 10¹⁵</td>
            <td><span class="ok-badge">🗓 ~70 dias</span></td>
            <td><span class="ok-badge">✔ BOM</span></td>
            <td class="bar-cell"><div class="bar-track"><div class="bar-fill" style="width:50%; background:var(--cyan)"></div></div></td>
          </tr>
          <tr class="highlight-row">
            <td><span class="type-pill pill-green">Tudo + 12 chars</span></td>
            <td class="combo-mono">94</td>
            <td class="combo-mono">12</td>
            <td class="combo-mono">4,76 × 10²³</td>
            <td><span class="safe-badge">🏛 ~15 bilhões de anos</span></td>
            <td><span class="safe-badge">✅ FORTE</span></td>
            <td class="bar-cell"><div class="bar-track"><div class="bar-fill" style="width:82%; background:var(--green)"></div></div></td>
          </tr>
          <tr class="highlight-row">
            <td><span class="type-pill pill-purple">Tudo + 16 chars</span></td>
            <td class="combo-mono">94</td>
            <td class="combo-mono">16</td>
            <td class="combo-mono">3,32 × 10³¹</td>
            <td><span class="safe-badge">♾ Maior que a idade do universo</span></td>
            <td><span class="safe-badge">🔐 IMQUEBRÁVEL</span></td>
            <td class="bar-cell"><div class="bar-track"><div class="bar-fill" style="width:100%; background:var(--purple)"></div></div></td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</section>

<!-- ── FORÇA BRUTA ── -->
<section id="forca-bruta">
  <div class="container">
    <div class="fade-in">
      <div class="section-label">05 — SIMULAÇÃO</div>
      <h2>Ataque de <em>Força Bruta</em></h2>
      <p class="section-intro">Simule um hacker tentando quebrar uma senha. Escolha o nível de proteção e veja por que senhas fortes são matematicamente impossíveis de quebrar.</p>
    </div>

    <div class="bf-controls fade-in">
      <button class="bf-btn bf-start" onclick="startAttack()">▶ Iniciar ataque</button>
      <button class="bf-btn bf-stop"  onclick="stopAttack()">■ Parar</button>
      <button class="bf-btn bf-reset" onclick="resetAttack()">↺ Reiniciar</button>
      <span style="margin-left:8px; font-family:var(--mono); font-size:12px; color:var(--muted)">Alvo:</span>
      <select id="bf-target-sel" onchange="changeTarget(this.value)" style="background:var(--navy3); border:1px solid rgba(0,200,255,0.2); border-radius:8px; padding:8px 14px; color:var(--white); font-family:var(--mono); font-size:12px; cursor:pointer;">
        <option value="weak">Senha fraca (4 dígitos numéricos)</option>
        <option value="medium" selected>Senha média (6 chars alfanuméricos)</option>
        <option value="strong">Senha forte (8 chars + símbolos)</option>
        <option value="fortress">Senha fortaleza (12 chars completos)</option>
      </select>
    </div>

    <div class="bf-layout fade-in">
      <div class="bf-panel">
        <div class="bf-panel-title">STATUS DO ATAQUE</div>
        <div class="stat-row">
          <span class="stat-key">Senha-alvo</span>
          <span class="stat-val" id="bf-target-display" style="color:var(--red)">——</span>
        </div>
        <div class="stat-row">
          <span class="stat-key">Total de combinações</span>
          <span class="stat-val" id="bf-total" style="color:var(--cyan)">——</span>
        </div>
        <div class="stat-row">
          <span class="stat-key">Tentativas testadas</span>
          <span class="stat-val" id="bf-tried" style="color:var(--amber)">0</span>
        </div>
        <div class="stat-row">
          <span class="stat-key">Velocidade</span>
          <span class="stat-val" style="color:var(--muted)">1 bilhão/seg</span>
        </div>
        <div class="stat-row">
          <span class="stat-key">Tempo estimado</span>
          <span class="stat-val" id="bf-eta" style="color:var(--green)">——</span>
        </div>
        <div class="stat-row">
          <span class="stat-key">Status</span>
          <span class="stat-val" id="bf-status" style="color:var(--muted)">AGUARDANDO</span>
        </div>
        <div style="margin-top:20px;">
          <div class="progress-label">
            <span>Progresso</span>
            <span id="bf-pct">0.000000000%</span>
          </div>
          <div class="progress-track">
            <div class="progress-fill" id="bf-progress-fill" style="width:0%"></div>
          </div>
        </div>
      </div>

      <div class="bf-panel">
        <div class="bf-panel-title">TERMINAL DE ATAQUE</div>
        <div class="terminal" id="bf-terminal">
          <div class="term-line"><span class="term-prompt">$ </span><span class="term-output">bruteforce_tool --ready</span></div>
          <div class="term-line"><span class="term-output">Aguardando configuração do alvo...</span></div>
          <div class="term-line"><span class="term-cursor"></span></div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ── UUID ── -->
<section id="uuid">
  <div class="container">
    <div class="fade-in">
      <div class="section-label">06 — EXEMPLO PRÁTICO</div>
      <h2>IDs únicos: <em>Combinatória no PIX</em></h2>
      <p class="section-intro">Cada transação PIX recebe um UUID — um identificador com 16³² combinações possíveis, garantindo unicidade matemática absoluta.</p>
    </div>

    <div class="uuid-display fade-in" id="uuid-display">
      <span class="uuid-part" id="u1">3f2504e0</span>
      <span class="uuid-dash">-</span>
      <span class="uuid-part" id="u2">4f89</span>
      <span class="uuid-dash">-</span>
      <span class="uuid-part" id="u3">11d3</span>
      <span class="uuid-dash">-</span>
      <span class="uuid-part" id="u4">9a0c</span>
      <span class="uuid-dash">-</span>
      <span class="uuid-part" id="u5">0305e82c3301</span>
      <button class="uuid-btn" onclick="genUUID()">⟳ Gerar novo</button>
    </div>

    <div class="cards-3 fade-in">
      <div class="card" style="--accent-color:var(--amber)">
        <div class="card-title">32 dígitos hex</div>
        <div class="card-desc">16 possibilidades por posição (0–9, a–f). Aplica-se o PFC: <span class="card-accent">16³² combinações</span>.</div>
      </div>
      <div class="card" style="--accent-color:var(--green)">
        <div class="card-title">340 undecilhões</div>
        <div class="card-desc">= 3,4 × 10³⁸ IDs únicos possíveis. <span class="card-accent" style="color:var(--green)">Impossível colidir</span> em qualquer escala humana.</div>
      </div>
      <div class="card" style="--accent-color:var(--purple)">
        <div class="card-title">Colisão ≈ 0</div>
        <div class="card-desc">Mesmo gerando <span class="card-accent" style="color:var(--purple)">trilhões de IDs por segundo</span> por bilhões de anos, a probabilidade de repetir é negligenciável.</div>
      </div>
    </div>
  </div>
</section>

<!-- ── DICA DE OURO ── -->
<section id="dica">
  <div class="container">
    <div class="gold-tip fade-in">
      <div class="gold-tip-badge">⭐ DICA DE OURO</div>
      <div class="gold-quote">A senha perfeita não é memorável —<br>é <em>matematicamente impossível</em> de quebrar.</div>
      <div class="gold-tips-grid">
        <div class="gtip">
          <div class="gtip-num">01</div>
          <div class="gtip-title">Comprimento > Complexidade</div>
          <div class="gtip-desc">Cada caractere a mais multiplica as combinações pelo tamanho do alfabeto. "senha2024!" é mais forte que "X!9" mesmo parecendo menos impressionante.</div>
        </div>
        <div class="gtip">
          <div class="gtip-num">02</div>
          <div class="gtip-title">Misture os tipos</div>
          <div class="gtip-desc">Aumentar o alfabeto de 10 (só números) para 94 (tudo) eleva cada posição em 9,4×. Com 8 posições: 94⁸ vs 10⁸ = diferença de 6 milhões de vezes.</div>
        </div>
        <div class="gtip">
          <div class="gtip-num">03</div>
          <div class="gtip-title">Não reutilize senhas</div>
          <div class="gtip-desc">1 vazamento compromete tudo. Use um gerenciador de senhas para ter senhas únicas e fortes em cada sistema, sem precisar memorizá-las.</div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ── REFLEXÃO ── -->
<section id="reflexao">
  <div class="container">
    <div class="fade-in">
      <div class="section-label">07 — REFLEXÃO FINAL</div>
      <h2>Como isso <em>evita erros humanos</em>?</h2>
    </div>

    <div class="reflection fade-in">
      <p style="font-size:16px; color:rgba(232,244,255,0.7); line-height:1.7; max-width:700px;">
        Um analista de TI que decide intuitivamente que "6 dígitos é suficiente" pode estar expondo milhões de clientes. A Análise Combinatória remove a subjetividade e transforma segurança em <strong style="color:var(--white)">cálculo objetivo</strong>.
      </p>
      <div class="reflection-grid">
        <div class="ref-card">
          <span class="ref-icon">🏦</span>
          <div class="ref-title" style="color:var(--green)">Para o banco</div>
          <div class="ref-body">Políticas de senha baseadas em matemática, não em "intuição de TI". Auditores podem verificar o nível de segurança com cálculos precisos, sem depender de opiniões.</div>
        </div>
        <div class="ref-card">
          <span class="ref-icon">👤</span>
          <div class="ref-title" style="color:var(--cyan)">Para o cliente</div>
          <div class="ref-body">Entender POR QUE senhas fortes funcionam motiva boas práticas. "Adicionar um símbolo aumenta o tempo de ataque de 2 dias para 70 dias" é mais persuasivo do que "use símbolos".</div>
        </div>
        <div class="ref-card">
          <span class="ref-icon">💻</span>
          <div class="ref-title" style="color:var(--amber)">Para o desenvolvedor</div>
          <div class="ref-body">Validar senhas com regras baseadas em combinatória, não em regex arbitrário. Impor mínimo de entropia calculada, garantindo segurança mensurável e documentável.</div>
        </div>
        <div class="ref-card">
          <span class="ref-icon">⚖️</span>
          <div class="ref-title" style="color:var(--purple)">Para o gestor</div>
          <div class="ref-body">Justificar investimentos em segurança com números reais. "Nossa política reduz a probabilidade de ataque bem-sucedido em 10.000.000×" é argumento irrefutável.</div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ══════════════════════════════════════════════════
     08 — MALWARE: REDLINE STEALER & DROPPER TROJANS
════════════════════════════════════════════════════ -->
<section id="malware">
  <div class="container">

    <!-- Hero do tópico -->
    <div class="fade-in">
      <div class="section-label">08 — AMEAÇAS REAIS</div>
      <h2>Quando a <em>senha não basta</em></h2>
    </div>

    <div class="malware-hero fade-in">
      <div class="malware-badge">ALERTA DE SEGURANÇA — MALWARE REAL</div>
      <div class="malware-title">
        <span class="red">Malware</span> e <span class="purple">Roubo de Identidade</span>
      </div>
      <p class="malware-intro">
        De nada adianta uma senha com 94⁸ combinações se um software malicioso captura
        seus dados <strong>antes</strong> de você digitá-los. Conheça duas das ameaças mais
        sofisticadas da atualidade — ferramentas que contornam completamente a matemática
        das senhas fortes.
      </p>
    </div>

    <!-- Stats rápidos -->
    <div class="malware-stats fade-in">
      <div class="mstat" style="--stat-color:var(--red); --stat-glow:rgba(255,59,92,0.3)">
        <div class="mstat-value">2020</div>
        <div class="mstat-label">Ano de surgimento<br>do RedLine Stealer</div>
      </div>
      <div class="mstat" style="--stat-color:var(--purple); --stat-glow:rgba(162,89,255,0.3)">
        <div class="mstat-value">#1</div>
        <div class="mstat-label">Infostealer mais ativo<br>globalmente (2022–2024)</div>
      </div>
      <div class="mstat" style="--stat-color:var(--amber); --stat-glow:rgba(245,166,35,0.3)">
        <div class="mstat-value">$150</div>
        <div class="mstat-label">Preço de venda<br>em fóruns russos (USD/mês)</div>
      </div>
      <div class="mstat" style="--stat-color:var(--cyan); --stat-glow:rgba(0,200,255,0.3)">
        <div class="mstat-value">170+</div>
        <div class="mstat-label">Países com vítimas<br>confirmadas</div>
      </div>
    </div>

    <!-- RedLine Stealer -->
    <div class="redline-card fade-in">
      <div class="redline-header">
        <div class="redline-icon-box">🔴</div>
        <div class="redline-meta">
          <div class="redline-name">RedLine Stealer</div>
          <div class="redline-sub">ORIGEM: RÚSSIA — CATEGORIA: INFOSTEALER — ATIVO DESDE: 2020</div>
          <div class="redline-tags">
            <span class="tag tag-red">Infostealer</span>
            <span class="tag tag-purple">MaaS (Malware-as-a-Service)</span>
            <span class="tag tag-amber">Roubo de credenciais</span>
            <span class="tag tag-muted">C2 via Telegram</span>
          </div>
        </div>
      </div>

      <div class="redline-body">
        O <strong>RedLine Stealer</strong> é um software malicioso de origem russa que emergiu em março de 2020
        e rapidamente se tornou o <strong>infostealer líder mundial</strong>. Diferente de vírus tradicionais,
        ele não destrói arquivos — seu objetivo é silenciosamente <strong>exfiltrar informações valiosas</strong>
        antes que a vítima perceba qualquer anomalia.<br><br>
        Comercializado em fóruns da Dark Web no modelo <strong>MaaS (Malware-as-a-Service)</strong>, qualquer
        criminoso sem conhecimento técnico pode alugar o RedLine por cerca de US$150/mês e receber
        um painel de controle completo com relatórios em tempo real das vítimas infectadas.
        As operações são coordenadas via <strong>canais privados no Telegram</strong>, tornando
        difícil o rastreamento pelas autoridades.
      </div>

      <div style="font-family:var(--mono); font-size:11px; color:var(--muted); letter-spacing:0.1em; margin-bottom:14px; text-transform:uppercase;">
        O QUE O REDLINE ROUBA:
      </div>
      <div class="steal-grid">
        <div class="steal-item">
          <span class="steal-emoji">🌐</span>
          <div class="steal-label">Senhas de Navegador</div>
          <div class="steal-desc">Chrome, Firefox, Edge — extrai o banco SQLite com todos os logins salvos</div>
        </div>
        <div class="steal-item">
          <span class="steal-emoji">💳</span>
          <div class="steal-label">Cartões de Crédito</div>
          <div class="steal-desc">Dados de cartões armazenados no autofill de qualquer navegador</div>
        </div>
        <div class="steal-item">
          <span class="steal-emoji">🪙</span>
          <div class="steal-label">Carteiras Cripto</div>
          <div class="steal-desc">MetaMask, Exodus, Electrum — arquivos wallet.dat e seed phrases</div>
        </div>
        <div class="steal-item">
          <span class="steal-emoji">🍪</span>
          <div class="steal-label">Cookies de Sessão</div>
          <div class="steal-desc">Permite acessar contas sem senha, bypassando 2FA em muitos serviços</div>
        </div>
        <div class="steal-item">
          <span class="steal-emoji">💬</span>
          <div class="steal-label">Apps de Mensagem</div>
          <div class="steal-desc">Telegram, Discord, Steam — tokens de autenticação e histórico</div>
        </div>
        <div class="steal-item">
          <span class="steal-emoji">📁</span>
          <div class="steal-label">Arquivos do Sistema</div>
          <div class="steal-desc">Documentos, imagens, arquivos de config filtrados por extensão</div>
        </div>
      </div>

      <!-- Timeline RedLine -->
      <div style="font-family:var(--mono); font-size:11px; color:var(--muted); letter-spacing:0.1em; margin-bottom:16px; text-transform:uppercase; margin-top:8px;">
        LINHA DO TEMPO:
      </div>
      <div class="timeline">
        <div class="tl-item">
          <div class="tl-dot"></div>
          <div class="tl-date">MARÇO 2020</div>
          <div class="tl-title">Surgimento nos fóruns russos</div>
          <div class="tl-body">Primeiras amostras identificadas em fóruns como XSS e Exploit.in. Vendido inicialmente como "ferramenta de pentest".</div>
        </div>
        <div class="tl-item">
          <div class="tl-dot purple"></div>
          <div class="tl-date">2021 — 2022</div>
          <div class="tl-title">Expansão global acelerada</div>
          <div class="tl-body">Distribuído via e-mails de phishing, cracks de software e vídeos no YouTube com links maliciosos. Ultrapassa Raccoon Stealer como infostealer mais usado do mundo.</div>
        </div>
        <div class="tl-item">
          <div class="tl-dot amber"></div>
          <div class="tl-date">2023</div>
          <div class="tl-title">Vazamento de 6 milhões de credenciais</div>
          <div class="tl-body">Grupo de pesquisa divulga base com mais de 6 milhões de pares de credenciais roubadas pelo RedLine, incluindo contas de bancos brasileiros.</div>
        </div>
        <div class="tl-item">
          <div class="tl-dot" style="border-color:var(--green)"></div>
          <div class="tl-date">OUTUBRO 2024</div>
          <div class="tl-title">Operação Magnus — Takedown parcial</div>
          <div class="tl-body">FBI, Europol e forças policiais de 7 países realizam operação coordenada, derrubando a infraestrutura do RedLine. Contudo, o código-fonte permanece circulando, e variantes continuam ativas.</div>
        </div>
      </div>
    </div>

    <!-- Dropper Trojans / Amadey -->
    <div class="dropper-card fade-in">
      <div class="dropper-header">
        <div class="dropper-icon-box">🪆</div>
        <div class="redline-meta">
          <div class="dropper-name">Dropper Trojans — Caso Amadey</div>
          <div class="dropper-sub">CATEGORIA: DROPPER / LOADER — FUNÇÃO: INSTALAR OUTROS MALWARES</div>
          <div class="redline-tags">
            <span class="tag tag-purple">Trojan Dropper</span>
            <span class="tag tag-red">Loader de Malware</span>
            <span class="tag tag-amber">Persistência</span>
            <span class="tag tag-muted">Usado com RedLine</span>
          </div>
        </div>
      </div>

      <div class="dropper-body">
        Um <strong>Dropper Trojan</strong> é um tipo de malware cujo único objetivo é entrar furtivamente
        no sistema da vítima e depois <strong>"soltar" (drop)</strong> outros malwares mais perigosos —
        como o próprio RedLine Stealer. É a primeira peça de um ataque em múltiplos estágios.<br><br>
        O <strong>Amadey Bot</strong>, ativo desde 2018, é um dos loaders mais utilizados em conjunto
        com o RedLine. Ele se infiltra via documentos Office infectados, instaladores falsos ou
        exploits de navegador, estabelece <strong>persistência no sistema</strong> (inicialização automática,
        entradas de registro) e então baixa e executa silenciosamente o payload final —
        frequentemente o RedLine — sem alertar o antivírus, pois usa técnicas de
        <strong>ofuscação de código e injeção de processo</strong>.
      </div>

      <!-- Fluxo de ataque -->
      <div class="attack-flow">
        <div class="flow-title">// CADEIA DE ATAQUE TÍPICA: AMADEY + REDLINE</div>
        <div class="flow-steps">
          <div class="flow-step">
            <div class="flow-step-num">ETAPA 01</div>
            <span class="flow-step-icon">📧</span>
            <div class="flow-step-label">VETOR INICIAL</div>
            <div class="flow-step-desc">E-mail phishing, crack de software, vídeo falso no YouTube</div>
          </div>
          <div class="flow-arrow">→</div>
          <div class="flow-step">
            <div class="flow-step-num">ETAPA 02</div>
            <span class="flow-step-icon">🪆</span>
            <div class="flow-step-label">AMADEY INSTALA</div>
            <div class="flow-step-desc">Dropper se instala, cria persistência e se conecta ao servidor C2</div>
          </div>
          <div class="flow-arrow">→</div>
          <div class="flow-step">
            <div class="flow-step-num">ETAPA 03</div>
            <span class="flow-step-icon">⬇️</span>
            <div class="flow-step-label">PAYLOAD BAIXADO</div>
            <div class="flow-step-desc">Amadey recebe ordem do C2 e faz download do RedLine Stealer</div>
          </div>
          <div class="flow-arrow">→</div>
          <div class="flow-step">
            <div class="flow-step-num">ETAPA 04</div>
            <span class="flow-step-icon">🔴</span>
            <div class="flow-step-label">REDLINE EXECUTA</div>
            <div class="flow-step-desc">Stealer coleta dados em segundos: senhas, cookies, carteiras</div>
          </div>
          <div class="flow-arrow">→</div>
          <div class="flow-step">
            <div class="flow-step-num">ETAPA 05</div>
            <span class="flow-step-icon">📤</span>
            <div class="flow-step-label">EXFILTRAÇÃO</div>
            <div class="flow-step-desc">Pacote ZIP com todos os dados enviado ao atacante via Telegram</div>
          </div>
        </div>
      </div>
    </div>

    <!-- Detalhes interativos (accordion) -->
    <div class="fade-in" style="margin-bottom:32px;">
      <div style="font-family:var(--mono); font-size:11px; color:var(--muted); letter-spacing:0.1em; text-transform:uppercase; margin-bottom:16px;">
        DETALHES TÉCNICOS — CLIQUE PARA EXPANDIR:
      </div>

      <div class="accordion-item" onclick="toggleAccordion(this)">
        <div class="accordion-header">
          <div class="accordion-label"><span class="accordion-icon">🎭</span> Como o RedLine bypassa o antivírus</div>
          <span class="accordion-chevron">▼</span>
        </div>
        <div class="accordion-body">
          <div class="accordion-content">
            O RedLine usa múltiplas técnicas de evasão. A principal é o <span class="highlight">Process Hollowing</span>:
            ele inicia um processo legítimo do Windows (como <strong>RegAsm.exe</strong>) em estado suspenso,
            substitui seu código na memória pelo código malicioso e o retoma — o antivírus vê apenas
            um processo Windows legítimo rodando.<br><br>
            Além disso, emprega <span class="hl-purple">ofuscação de strings</span> (nomes de funções embaralhados),
            <span class="hl-amber">verificação de ambiente sandbox</span> (detecta se está rodando em VM de análise e
            fica inativo) e comunicação criptografada com o servidor de comando e controle, dificultando
            a detecção por firewalls e IDS.
          </div>
        </div>
      </div>

      <div class="accordion-item" onclick="toggleAccordion(this)">
        <div class="accordion-header">
          <div class="accordion-label"><span class="accordion-icon">🍪</span> Por que roubar cookies é mais perigoso que senhas</div>
          <span class="accordion-chevron">▼</span>
        </div>
        <div class="accordion-body">
          <div class="accordion-content">
            Quando você faz login em um site, o servidor gera um <strong>cookie de sessão</strong> — uma
            string aleatória que identifica sua sessão autenticada. Se o RedLine roubar esse cookie,
            o atacante pode <span class="highlight">importá-lo no navegador dele</span> e acessar sua conta
            <strong>como se fosse você</strong>, sem precisar da sua senha.<br><br>
            O pior: isso <span class="hl-purple">bypassa completamente o 2FA (autenticação de dois fatores)</span>.
            Como a sessão já está autenticada, o sistema não pede o segundo fator novamente.
            É por isso que especialistas alertam que 2FA não é proteção suficiente contra infostealers —
            você precisa também de proteção contra a infecção em si.
          </div>
        </div>
      </div>

      <div class="accordion-item" onclick="toggleAccordion(this)">
        <div class="accordion-header">
          <div class="accordion-label"><span class="accordion-icon">🪆</span> A economia criminosa: MaaS e afiliados</div>
          <span class="accordion-chevron">▼</span>
        </div>
        <div class="accordion-body">
          <div class="accordion-content">
            O RedLine opera como um <span class="highlight">negócio estruturado</span>. Os desenvolvedores
            (provavelmente um grupo russo chamado <strong>"RedLine Dev"</strong>) criam e mantêm o malware.
            Afiliados pagam uma assinatura mensal e recebem acesso ao <span class="hl-purple">painel de controle</span>
            — uma interface web onde visualizam em tempo real as credenciais roubadas, organizadas por
            país, navegador, tipo de dado e valor estimado.<br><br>
            Os dados roubados são vendidos em marketplaces como o extinto <strong>Genesis Market</strong>
            e o <strong>Russian Market</strong>, onde credenciais de uma conta bancária com saldo alto
            podem valer <span class="hl-amber">centenas de dólares</span>. É uma cadeia completa de
            crime-as-a-service, da produção à monetização.
          </div>
        </div>
      </div>

      <div class="accordion-item" onclick="toggleAccordion(this)">
        <div class="accordion-header">
          <div class="accordion-label"><span class="accordion-icon">🇧🇷</span> O Brasil no radar do RedLine</div>
          <span class="accordion-chevron">▼</span>
        </div>
        <div class="accordion-body">
          <div class="accordion-content">
            O Brasil é um dos países mais visados. Relatórios da empresa de cibersegurança
            <strong>Kaspersky</strong> e da <strong>Axur</strong> apontam o país como um dos 5 mais
            afetados por infostealers em toda a América Latina.<br><br>
            Os vetores mais comuns no Brasil incluem <span class="highlight">cracks de software e jogos</span>
            distribuídos em grupos de WhatsApp e Telegram, <span class="hl-purple">instaladores falsos
            de aplicativos populares</span> (NF-e, SPED, Nota Fiscal), e <span class="hl-amber">vídeos no
            YouTube sobre "como ganhar dinheiro"</span> com links maliciosos na descrição. A combinação
            de alta taxa de pirataria de software e baixa conscientização sobre segurança digital
            torna o ambiente particularmente favorável para os atacantes.
          </div>
        </div>
      </div>
    </div>

    <!-- Proteção -->
    <div class="protection-box fade-in">
      <div class="protection-title">🛡️ Como se Proteger</div>
      <p style="font-size:14px; color:rgba(232,244,255,0.6); line-height:1.7; max-width:680px; margin-top:8px;">
        Senhas fortes são necessárias, mas não suficientes. A proteção real contra infostealers exige uma abordagem em múltiplas camadas:
      </p>
      <div class="protection-grid">
        <div class="prot-item">
          <span class="prot-icon">🚫</span>
          <div class="prot-title">Nunca instale software pirata</div>
          <div class="prot-desc">Cracks, keygens e ativadores são os principais vetores de dropper trojans. Use apenas software licenciado ou open source de fontes oficiais.</div>
        </div>
        <div class="prot-item">
          <span class="prot-icon">🔑</span>
          <div class="prot-title">Não salve senhas no navegador</div>
          <div class="prot-desc">O banco de dados de senhas do Chrome/Firefox é o primeiro alvo do RedLine. Use um gerenciador dedicado como Bitwarden ou 1Password.</div>
        </div>
        <div class="prot-item">
          <span class="prot-icon">🔄</span>
          <div class="prot-title">Mantenha o sistema atualizado</div>
          <div class="prot-desc">Muitos droppers exploram vulnerabilidades do Windows e navegadores. Atualizações automáticas fecham essas brechas antes que sejam exploradas.</div>
        </div>
        <div class="prot-item">
          <span class="prot-icon">🔍</span>
          <div class="prot-title">Monitore vazamentos</div>
          <div class="prot-desc">Use o serviço Have I Been Pwned (haveibeenpwned.com) para verificar se seus e-mails aparecem em bases de dados vazadas por infostealers.</div>
        </div>
        <div class="prot-item">
          <span class="prot-icon">🛡️</span>
          <div class="prot-title">Antivírus com proteção comportamental</div>
          <div class="prot-desc">Soluções como Windows Defender atualizado, Malwarebytes ou Kaspersky detectam comportamentos suspeitos (extração de banco SQLite de navegador) mesmo sem assinatura do malware.</div>
        </div>
        <div class="prot-item">
          <span class="prot-icon">🍪</span>
          <div class="prot-title">Sessões com expiração curta</div>
          <div class="prot-desc">Para contas críticas (banco, e-mail), ative "encerrar sessão após X minutos". Cookies expirados são inúteis para atacantes que os roubaram horas antes.</div>
        </div>
      </div>
    </div>

  </div>
</section>

<!-- ── FOOTER ── -->
<footer>
  <div>
    <span>Análise Combinatória: Segurança e Possibilidades</span> — Gleise · Claudinei · Isabella · Marcio
  </div>
  <div style="margin-top:8px; opacity:0.5">
    Desenvolvido por Claudinei Feliz
  </div>
</footer>

<script>
// ══════════════════════════════════════════════════════
// PARTICLES
// ══════════════════════════════════════════════════════
(function() {
  const container = document.getElementById('particles');
  for (let i = 0; i < 30; i++) {
    const p = document.createElement('div');
    p.className = 'particle';
    const left  = Math.random() * 100;
    const dur   = 8 + Math.random() * 14;
    const delay = Math.random() * -20;
    const drift = (Math.random() - 0.5) * 200;
    p.style.cssText = `left:${left}%; animation-duration:${dur}s; animation-delay:${delay}s; --drift:${drift}px;`;
    container.appendChild(p);
  }
})();

// ══════════════════════════════════════════════════════
// FADE IN OBSERVER
// ══════════════════════════════════════════════════════
const io = new IntersectionObserver((entries) => {
  entries.forEach(e => { if (e.isIntersecting) e.target.classList.add('visible'); });
}, { threshold: 0.1 });

document.querySelectorAll('.fade-in').forEach(el => io.observe(el));

// ══════════════════════════════════════════════════════
// UTILS
// ══════════════════════════════════════════════════════
function fmtCombos(n) {
  if (n >= 1e30) return (n/1e30).toFixed(2) + ' × 10³⁰';
  if (n >= 1e27) return (n/1e27).toFixed(2) + ' × 10²⁷';
  if (n >= 1e24) return (n/1e24).toFixed(2) + ' × 10²⁴';
  if (n >= 1e21) return (n/1e21).toFixed(2) + ' × 10²¹';
  if (n >= 1e18) return (n/1e18).toFixed(2) + ' Qi';
  if (n >= 1e15) return (n/1e15).toFixed(2) + ' Qa';
  if (n >= 1e12) return (n/1e12).toFixed(2) + ' Tri';
  if (n >= 1e9)  return (n/1e9).toFixed(2)  + ' Bi';
  if (n >= 1e6)  return (n/1e6).toFixed(2)  + ' Mi';
  if (n >= 1e3)  return (n/1e3).toFixed(1)  + ' Mil';
  return n.toFixed(0);
}

function fmtTime(secs) {
  if      (secs < 0.001)    return '< 1ms';
  else if (secs < 1)        return (secs*1000).toFixed(0) + ' ms';
  else if (secs < 60)       return secs.toFixed(1) + ' seg';
  else if (secs < 3600)     return (secs/60).toFixed(1) + ' min';
  else if (secs < 86400)    return (secs/3600).toFixed(1) + ' horas';
  else if (secs < 2592000)  return (secs/86400).toFixed(0) + ' dias';
  else if (secs < 31536000) return (secs/2592000).toFixed(0) + ' meses';
  else if (secs < 3.156e10) return (secs/31536000).toFixed(0) + ' anos';
  else if (secs < 3.156e13) return (secs/3.156e10).toFixed(0) + ' mil anos';
  else if (secs < 3.156e16) return (secs/3.156e13).toFixed(0) + ' Mi de anos';
  else if (secs < 3.156e19) return (secs/3.156e16).toFixed(0) + ' Bi de anos';
  else                      return '> idade do universo';
}

function getTimeColor(secs) {
  if (secs < 3600)      return 'red';
  if (secs < 86400)     return 'amber';
  if (secs < 31536000)  return 'amber';
  if (secs < 3.156e13)  return 'cyan';
  return 'green';
}

function randHex(n) {
  const chars = '0123456789abcdef';
  return Array.from({length:n}, () => chars[Math.floor(Math.random()*16)]).join('');
}

// ══════════════════════════════════════════════════════
// PFC DEMO
// ══════════════════════════════════════════════════════
(function buildPFC() {
  const container = document.getElementById('pfc-slots');
  for (let i = 0; i < 6; i++) {
    if (i > 0) {
      const x = document.createElement('span');
      x.className = 'mult-sign';
      x.textContent = '×';
      container.appendChild(x);
    }
    const slot = document.createElement('div');
    slot.className = 'slot';
    slot.innerHTML = `<div class="slot-value">0–9</div><div class="slot-label">pos ${i+1}</div>`;
    container.appendChild(slot);
  }
})();

// ══════════════════════════════════════════════════════
// CALCULATOR STATE
// ══════════════════════════════════════════════════════
// ─────────────────────────────────────────────────────
// BUG FIX — Alfabeto de símbolos corrigido para 32 chars
// ASCII imprimíveis não-alfanuméricos: dec 33–126 menos
// letras (a-z, A-Z) e dígitos (0-9) = exatamente 32.
// Os 3 chars que faltavam no original: " ' \
// ─────────────────────────────────────────────────────
const CHARS = {
  nums:    '0123456789',
  alpha:   'abcdefghijklmnopqrstuvwxyz',
  upper:   'ABCDEFGHIJKLMNOPQRSTUVWXYZ',
  special: '!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~'
  //         ^  ^  ^   note: 32 chars — inclui " ' e \
};

// Verifica no console para transparência:
console.log('[CALC] Alfabeto de símbolos:', CHARS.special.length, 'chars →', CHARS.special);

const state = { nums: true, alpha: false, upper: false, special: false, len: 8 };

function getAlphabet() {
  let a = '';
  if (state.nums)    a += CHARS.nums;
  if (state.alpha)   a += CHARS.alpha;
  if (state.upper)   a += CHARS.upper;
  if (state.special) a += CHARS.special;
  return a || CHARS.nums;
}

function toggleType(key) {
  state[key] = !state[key];
  const card = document.querySelector(`.toggle-card[data-key="${key}"]`);
  if (card) card.classList.toggle('on', state[key]);
  updateCalc();
}

function onSlider(val) {
  state.len = parseInt(val);
  document.getElementById('len-display').textContent = val;
  updateCalc();
}

function updateCalc() {
  const alfa = getAlphabet();
  const K = alfa.length;
  const N = state.len;
  const combos = Math.pow(K, N);
  const secs   = combos / 1e9;
  const tc     = getTimeColor(secs);

  // Update alphabet display — shows real count including special=32
  document.getElementById('rd-alphabet').textContent = K;
  document.getElementById('rd-combos').textContent   = fmtCombos(combos);

  const rdTime = document.getElementById('rd-time');
  rdTime.textContent = fmtTime(secs);
  rdTime.className = `rd-value ${tc}`;

  // Update hero stats
  document.getElementById('hero-alfa').textContent  = K;
  document.getElementById('hero-len').textContent   = N;
  document.getElementById('hero-comb').textContent  = fmtCombos(combos);
  document.getElementById('hero-tempo').textContent = fmtTime(secs);

  // Update tc-chars badges to reflect real sizes
  document.getElementById('tc-chars-nums').textContent    = CHARS.nums.length;
  document.getElementById('tc-chars-alpha').textContent   = CHARS.alpha.length;
  document.getElementById('tc-chars-upper').textContent   = CHARS.upper.length;
  document.getElementById('tc-chars-special').textContent = CHARS.special.length; // always 32

  refreshPassword();
}

function refreshPassword() {
  const alfa = getAlphabet();
  const N = state.len;
  const container = document.getElementById('pwd-display');
  container.querySelectorAll('.pwd-char').forEach(c => c.remove());
  const refBtn = container.querySelector('.pwd-refresh');

  Array.from({length: N}, () => alfa[Math.floor(Math.random() * alfa.length)]).forEach(c => {
    const span = document.createElement('span');
    span.className = 'pwd-char';
    let type = 'num';
    if (CHARS.alpha.includes(c) || CHARS.upper.includes(c)) type = 'alpha';
    if (CHARS.special.includes(c)) type = 'special';
    span.classList.add(type);
    span.textContent = c;
    container.insertBefore(span, refBtn);
  });
}

updateCalc();

// ══════════════════════════════════════════════════════
// BRUTE FORCE SIMULATOR
// ══════════════════════════════════════════════════════
const BF_TARGETS = {
  weak:     { name: '1234',          combos: 1e4,    alpha: 10, len: 4  },
  medium:   { name: 'b3nk0',         combos: 2.18e9, alpha: 36, len: 6  },
  strong:   { name: 'S3cur3!7',      combos: 6.1e15, alpha: 94, len: 8  },
  fortress: { name: 'P@$$w0rd!Str0', combos: 4.76e23, alpha: 94, len: 12 },
};

let bfTarget  = BF_TARGETS.medium;
let bfRunning = false;
let bfTried   = 0;
let bfInterval = null;

function termPrint(cls, text) {
  const t = document.getElementById('bf-terminal');
  const line = document.createElement('div');
  line.className = 'term-line';
  line.innerHTML = `<span class="term-${cls}">${text}</span>`;
  t.appendChild(line);
  t.scrollTop = t.scrollHeight;
  while (t.children.length > 32) t.removeChild(t.firstChild);
}

function changeTarget(key) {
  bfTarget = BF_TARGETS[key];
  resetAttack();
  document.getElementById('bf-target-display').textContent = bfTarget.name;
  document.getElementById('bf-total').textContent = fmtCombos(bfTarget.combos);
  document.getElementById('bf-eta').textContent   = fmtTime(bfTarget.combos / 1e9);
  document.getElementById('bf-tried').textContent = '0';
  document.getElementById('bf-pct').textContent   = '0.000000%';
  document.getElementById('bf-progress-fill').style.width = '0%';
  document.getElementById('bf-status').textContent  = 'AGUARDANDO';
  document.getElementById('bf-status').style.color  = 'var(--muted)';
}

changeTarget('medium');

function startAttack() {
  if (bfRunning) return;
  bfRunning = true;
  document.getElementById('bf-status').textContent = 'EM EXECUÇÃO';
  document.getElementById('bf-status').style.color = 'var(--red)';

  const t = document.getElementById('bf-terminal');
  t.innerHTML = '';
  termPrint('info', `bruteforce_tool --target "${bfTarget.name}" --speed 1B/s`);
  termPrint('output', `Alfabeto: ${bfTarget.alpha} chars | Comprimento: ${bfTarget.len}`);
  termPrint('output', `Total de combinações: ${fmtCombos(bfTarget.combos)}`);
  termPrint('output', `Tempo estimado: ${fmtTime(bfTarget.combos / 1e9)}`);
  termPrint('info', '--- Iniciando ataque ---');

  const totalCombos  = bfTarget.combos;
  const speedPerTick = Math.max(1, totalCombos / 200);
  const isInstant    = totalCombos < 1e6;

  if (isInstant) {
    setTimeout(() => {
      bfTried = totalCombos;
      termPrint('success', `[FOUND] Senha encontrada: "${bfTarget.name}"!`);
      document.getElementById('bf-progress-fill').style.width = '100%';
      document.getElementById('bf-tried').textContent = fmtCombos(totalCombos);
      document.getElementById('bf-pct').textContent   = '100.000000%';
      document.getElementById('bf-status').textContent = '✓ SENHA ENCONTRADA!';
      document.getElementById('bf-status').style.color = 'var(--red)';
      bfRunning = false;
    }, 600);
    return;
  }

  let tick = 0;
  bfInterval = setInterval(() => {
    if (!bfRunning) { clearInterval(bfInterval); return; }
    bfTried += speedPerTick;
    tick++;

    if (bfTried >= totalCombos) {
      bfTried = totalCombos;
      clearInterval(bfInterval);
      bfRunning = false;
      document.getElementById('bf-progress-fill').style.width = '100%';
      document.getElementById('bf-status').textContent = '✓ ENCONTRADA (simulação)';
      document.getElementById('bf-status').style.color = 'var(--red)';
      termPrint('success', `[SIMULAÇÃO] Completado após ${fmtTime(totalCombos/1e9)}`);
      termPrint('info', 'Na vida real: levaria todo esse tempo para quebrar.');
    }

    const pct    = Math.min(100, (bfTried / totalCombos) * 100);
    const barPct = Math.pow(pct / 100, 0.15) * 100;
    document.getElementById('bf-progress-fill').style.width = barPct + '%';
    document.getElementById('bf-tried').textContent = fmtCombos(bfTried);

    const pctStr = pct < 0.000001
      ? pct.toExponential(4) + '%'
      : pct.toFixed(6) + '%';
    document.getElementById('bf-pct').textContent = pctStr;

    if (tick % 12 === 0) {
      const pool = '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!@#$%';
      const randPwd = Array.from({length: bfTarget.len}, () => pool[Math.floor(Math.random()*pool.length)]).join('');
      termPrint('output', `[TENTANDO] ${randPwd} — FALHOU`);
    }
  }, 80);
}

function stopAttack() {
  bfRunning = false;
  clearInterval(bfInterval);
  document.getElementById('bf-status').textContent = 'PAUSADO';
  document.getElementById('bf-status').style.color = 'var(--amber)';
  termPrint('info', '--- Ataque pausado pelo operador ---');
}

function resetAttack() {
  stopAttack();
  bfTried = 0;
  const t = document.getElementById('bf-terminal');
  t.innerHTML = '';
  termPrint('prompt', '$ ');
  termPrint('output', 'bruteforce_tool --ready');
  termPrint('output', 'Aguardando configuração do alvo...');
  document.getElementById('bf-progress-fill').style.width = '0%';
  document.getElementById('bf-tried').textContent = '0';
  document.getElementById('bf-pct').textContent   = '0.000000%';
  document.getElementById('bf-status').textContent = 'AGUARDANDO';
  document.getElementById('bf-status').style.color = 'var(--muted)';
}

// ══════════════════════════════════════════════════════
// UUID GENERATOR
// ══════════════════════════════════════════════════════
function genUUID() {
  const parts = [8,4,4,4,12];
  const ids   = ['u1','u2','u3','u4','u5'];
  parts.forEach((len, i) => {
    const el = document.getElementById(ids[i]);
    el.style.opacity = '0';
    setTimeout(() => {
      el.textContent = randHex(len);
      el.style.opacity = '1';
      el.style.transition = 'opacity 0.3s';
    }, i * 60 + 100);
  });
}

// ══════════════════════════════════════════════════════
// ACCORDION (malware section)
// ══════════════════════════════════════════════════════
function toggleAccordion(item) {
  const wasOpen = item.classList.contains('open');
  // close all
  document.querySelectorAll('.accordion-item.open').forEach(el => el.classList.remove('open'));
  if (!wasOpen) item.classList.add('open');
}

// ══════════════════════════════════════════════════════
// HERO ANIMATE ON SCROLL
// ══════════════════════════════════════════════════════
let heroAnimated = false;
const heroObs = new IntersectionObserver((entries) => {
  entries.forEach(e => {
    if (e.isIntersecting && !heroAnimated) {
      heroAnimated = true;
      updateCalc();
    }
  });
}, { threshold: 0.3 });

const heroEl = document.querySelector('.hero');
if (heroEl) heroObs.observe(heroEl);
</script>
</body>
</html>
"""

def main():
    tmp = tempfile.NamedTemporaryFile(
        mode='w',
        suffix='.html',
        delete=False,
        encoding='utf-8'
    )
    tmp.write(HTML_CONTENT)
    tmp.flush()
    tmp.close()

    print("=" * 60)
    print("  Análise Combinatória: Segurança e Possibilidades")
    print("  Matemática Discreta — Gleise · Claudinei · Isabella · Marcio")
    print("=" * 60)
    print(f"\n  Abrindo aplicação em: {tmp.name}")
    print("\n  Funcionalidades:")
    print("  ✦ Calculadora interativa (BUG CORRIGIDO: 94 chars totais)")
    print("  ✦ Simulador de ataque de força bruta")
    print("  ✦ Tabela comparativa de níveis de segurança")
    print("  ✦ Gerador de UUID (IDs bancários)")
    print("  ✦ Princípio Fundamental da Contagem animado")
    print("  ✦ [NOVO] Seção: RedLine Stealer & Dropper Trojans")
    print("\n  Pressione Ctrl+C para encerrar.\n")

    webbrowser.open(f'file://{tmp.name}')

    try:
        import time
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n  Encerrando...")
        os.unlink(tmp.name)

if __name__ == '__main__':
    main()
