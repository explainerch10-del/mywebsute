import os
import urllib.parse
from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)

# Mock database of leads submitted through the website
CONTACTS_DATABASE = []

# Dynamic Data Analytics Engine (validates Python/Power BI data science expertise)
ANALYTICS_DATA = {
    "all": {
        "kpiDelivered": "148",
        "kpiHours": "2,410+",
        "kpiPrecision": "99.4%",
        "kpiSatisfaction": "100%",
        "lineLabels": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "lineData": [42, 58, 81, 95, 120, 148],
        "doughnutLabels": ["AI Automation", "Web Dev", "Power BI"],
        "doughnutData": [35, 45, 20]
    },
    "automation": {
        "kpiDelivered": "64",
        "kpiHours": "1,850",
        "kpiPrecision": "99.8%",
        "kpiSatisfaction": "100%",
        "lineLabels": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "lineData": [15, 28, 41, 52, 58, 64],
        "doughnutLabels": ["AI Automation", "Idle Hours saved"],
        "doughnutData": [75, 25]
    },
    "web": {
        "kpiDelivered": "84",
        "kpiHours": "560+",
        "kpiPrecision": "98.9%",
        "kpiSatisfaction": "100%",
        "lineLabels": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "lineData": [27, 30, 40, 43, 62, 84],
        "doughnutLabels": ["WordPress Themeing", "WooCommerce", "FastAPI backend"],
        "doughnutData": [50, 30, 20]
    }
}

PORTFOLIO_HTML = """
<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ali Haider | Python Portfolio & Analytics</title>
    <!-- Tailwind CSS CDN -->
    <script src="https://cdn.tailwindcss.com"></script>
    <!-- Google Fonts: Inter & JetBrains Mono -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">
    <!-- FontAwesome Icons -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <!-- Chart.js for Interactive Dashboard -->
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <!-- Typed.js for Dynamic Hero Roles -->
    <script src="https://cdnjs.cloudflare.com/ajax/libs/typed.js/2.0.12/typed.min.js"></script>

    <script>
        tailwind.config = {
            theme: {
                extend: {
                    fontFamily: {
                        sans: ['Inter', 'sans-serif'],
                        mono: ['JetBrains Mono', 'monospace'],
                    },
                    colors: {
                        brand: {
                            dark: '#0B0F19',
                            card: '#161D30',
                            accent: '#3B82F6', // Python Blue
                            emerald: '#10B981', // Power BI Green / Success
                            purple: '#8B5CF6', // AI Automation Purple
                            orange: '#F59E0B', // WordPress Orange
                        }
                    },
                    boxShadow: {
                        'glow-blue': '0 0 20px rgba(59, 130, 246, 0.15)',
                        'glow-purple': '0 0 20px rgba(139, 92, 246, 0.2)',
                        'glow-emerald': '0 0 20px rgba(16, 185, 129, 0.15)',
                    }
                }
            }
        }
    </script>
    
    <style>
        body {
            background-color: #0B0F19;
            color: #F3F4F6;
            overflow-x: hidden;
        }
        ::-webkit-scrollbar {
            width: 8px;
        }
        ::-webkit-scrollbar-track {
            background: #0B0F19;
        }
        ::-webkit-scrollbar-thumb {
            background: #1F2937;
            border-radius: 4px;
        }
        ::-webkit-scrollbar-thumb:hover {
            background: #3B82F6;
        }
        .glow-orb {
            position: absolute;
            border-radius: 50%;
            filter: blur(120px);
            opacity: 0.15;
            z-index: 0;
            pointer-events: none;
        }
    </style>
</head>
<body class="font-sans antialiased">

    <!-- Glowing Aesthetics -->
    <div class="glow-orb bg-brand-accent w-[400px] h-[400px] top-[10%] left-[-10%]"></div>
    <div class="glow-orb bg-brand-purple w-[500px] h-[500px] top-[40%] right-[-10%]"></div>
    <div class="glow-orb bg-brand-emerald w-[350px] h-[350px] bottom-[10%] left-[20%]"></div>

    <!-- Sticky Navigation -->
    <nav class="sticky top-0 z-50 backdrop-blur-md bg-brand-dark/80 border-b border-gray-800/80 transition-all duration-300">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex items-center justify-between h-16 sm:h-20">
                <div class="flex-shrink-0 flex items-center">
                    <a href="#" class="text-xl font-bold tracking-wider text-transparent bg-clip-text bg-gradient-to-r from-brand-accent via-brand-purple to-brand-emerald font-mono">
                        &lt;ALI HAIDER /&gt;
                    </a>
                </div>
                <!-- Desktop Navigation Menu -->
                <div class="hidden md:flex space-x-8 items-center">
                    <a href="#about" class="text-gray-300 hover:text-brand-accent transition duration-200 text-sm font-medium">About</a>
                    <a href="#skills" class="text-gray-300 hover:text-brand-purple transition duration-200 text-sm font-medium">Skills</a>
                    <a href="#services" class="text-gray-300 hover:text-brand-emerald transition duration-200 text-sm font-medium">Services</a>
                    <a href="#dashboard" class="text-gray-300 hover:text-brand-accent transition duration-200 text-sm font-medium flex items-center gap-1">
                        <span class="w-2 h-2 bg-brand-emerald rounded-full animate-ping"></span> Live Python API
                    </a>
                    <a href="#contact" class="text-gray-300 hover:text-brand-accent transition duration-200 text-sm font-medium">Contact</a>
                    <a href="https://wa.me/923096088778" target="_blank" class="px-5 py-2.5 rounded-full bg-gradient-to-r from-brand-accent to-brand-purple hover:opacity-90 text-white font-medium text-sm shadow-glow-blue transition-all duration-300">
                        <i class="fab fa-whatsapp mr-1 text-base"></i> Let's Chat
                    </a>
                </div>
                <!-- Mobile Menu Button -->
                <div class="md:hidden">
                    <button id="mobile-menu-btn" class="text-gray-400 hover:text-white focus:outline-none focus:ring-2 focus:ring-brand-accent p-2 rounded-lg">
                        <i class="fa-solid fa-bars text-xl"></i>
                    </button>
                </div>
            </div>
        </div>
        <!-- Mobile Dropdown Menu -->
        <div id="mobile-menu" class="hidden md:hidden bg-brand-dark/95 border-b border-gray-800 px-4 pt-2 pb-6 space-y-3">
            <a href="#about" class="block text-gray-300 hover:text-brand-accent py-2 font-medium">About</a>
            <a href="#skills" class="block text-gray-300 hover:text-brand-purple py-2 font-medium">Skills</a>
            <a href="#services" class="block text-gray-300 hover:text-brand-emerald py-2 font-medium">Services</a>
            <a href="#dashboard" class="block text-gray-300 hover:text-brand-accent py-2 font-medium flex items-center gap-2">
                <span class="w-2 h-2 bg-brand-emerald rounded-full animate-pulse"></span> Live Python API
            </a>
            <a href="#contact" class="block text-gray-300 hover:text-brand-accent py-2 font-medium">Contact</a>
            <a href="https://wa.me/923096088778" target="_blank" class="w-full text-center block px-5 py-3 rounded-xl bg-gradient-to-r from-brand-accent to-brand-purple text-white font-medium shadow-glow-blue">
                <i class="fab fa-whatsapp mr-1"></i> WhatsApp Me
            </a>
        </div>
    </nav>

    <!-- Hero Section -->
    <header class="relative min-h-[calc(100vh-80px)] flex items-center justify-center px-4 sm:px-6 lg:px-8 overflow-hidden py-12">
        <div class="max-w-7xl w-full grid grid-cols-1 lg:grid-cols-12 gap-12 items-center z-10">
            <!-- Left Hero Content -->
            <div class="lg:col-span-7 space-y-6 text-center lg:text-left">
                <div class="inline-flex items-center gap-2 px-3 py-1.5 rounded-full bg-brand-accent/10 border border-brand-accent/20 text-brand-accent text-xs font-mono tracking-wide mx-auto lg:mx-0">
                    <span class="w-2 h-2 rounded-full bg-brand-accent animate-pulse"></span> Powered by Flask Backend
                </div>
                <h1 class="text-4xl sm:text-5xl lg:text-7xl font-extrabold tracking-tight text-white leading-tight">
                    Hi, I'm <span class="text-transparent bg-clip-text bg-gradient-to-r from-brand-accent via-brand-purple to-brand-emerald">Ali Haider</span>
                </h1>
                <h2 class="text-xl sm:text-2xl lg:text-3xl font-medium text-gray-300 h-[40px]">
                    I am a <span id="typed-roles" class="text-brand-accent border-b-2 border-brand-accent pb-1 font-mono"></span>
                </h2>
                <p class="text-base sm:text-lg text-gray-400 max-w-xl mx-auto lg:mx-0 leading-relaxed">
                    Bridging the gap between dynamic scripting and business intelligence. I build high-performance Python engines, automated AI workflows, robust Power BI dashboards, and customizable WordPress websites.
                </p>
                <div class="flex flex-col sm:flex-row gap-4 justify-center lg:justify-start pt-4">
                    <a href="#dashboard" class="px-8 py-4 rounded-xl bg-gradient-to-r from-brand-accent via-brand-purple to-brand-emerald hover:opacity-95 text-white font-semibold flex items-center justify-center gap-2 shadow-lg hover:translate-y-[-2px] transition duration-200">
                        <i class="fa-solid fa-chart-line"></i> View Live Python API
                    </a>
                    <a href="#contact" class="px-8 py-4 rounded-xl bg-brand-card hover:bg-gray-800 border border-gray-700 text-white font-semibold flex items-center justify-center gap-2 hover:translate-y-[-2px] transition duration-200">
                        <i class="fa-regular fa-envelope"></i> Get In Touch
                    </a>
                </div>
            </div>

            <!-- Right Hero Decorative Content -->
            <div class="lg:col-span-5 flex justify-center items-center relative">
                <!-- Floating Icons -->
                <div class="absolute -top-4 -left-4 w-12 h-12 bg-brand-orange/10 border border-brand-orange/30 rounded-2xl flex items-center justify-center animate-bounce text-brand-orange text-lg">
                    <i class="fab fa-wordpress"></i>
                </div>
                <div class="absolute top-12 -right-4 w-14 h-14 bg-brand-accent/10 border border-brand-accent/30 rounded-2xl flex items-center justify-center animate-pulse text-brand-accent text-2xl" style="animation-delay: 1s">
                    <i class="fab fa-python"></i>
                </div>
                <div class="absolute bottom-8 -left-6 w-14 h-14 bg-brand-emerald/10 border border-brand-emerald/30 rounded-2xl flex items-center justify-center animate-pulse text-brand-emerald text-xl" style="animation-delay: 2s">
                    <i class="fa-solid fa-chart-pie"></i>
                </div>
                <div class="absolute -bottom-2 right-4 w-12 h-12 bg-brand-purple/10 border border-brand-purple/30 rounded-2xl flex items-center justify-center animate-bounce text-brand-purple text-lg" style="animation-delay: 0.5s">
                    <i class="fa-solid fa-robot"></i>
                </div>

                <!-- Live Python Code Terminal Graphic -->
                <div class="relative w-full max-w-[360px] aspect-square bg-gradient-to-tr from-brand-card to-gray-800 rounded-3xl p-6 border border-gray-700 shadow-2xl relative overflow-hidden group">
                    <div class="absolute inset-0 bg-brand-accent/5 opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
                    <div class="h-full flex flex-col justify-between font-mono text-xs text-gray-400">
                        <div class="flex items-center justify-between border-b border-gray-700 pb-3">
                            <div class="flex items-center gap-1.5">
                                <span class="w-3 h-3 rounded-full bg-red-500"></span>
                                <span class="w-3 h-3 rounded-full bg-yellow-500"></span>
                                <span class="w-3 h-3 rounded-full bg-green-500"></span>
                            </div>
                            <span class="text-[10px] text-gray-500">ali_haider_server.py</span>
                        </div>
                        <div class="flex-grow py-4 space-y-2.5 overflow-hidden">
                            <p class="text-brand-accent"><span class="text-brand-purple">from</span> flask <span class="text-brand-purple">import</span> Flask, jsonify</p>
                            <p class="text-gray-500"># Setting up active portfolio app</p>
                            <p class="text-white">app = Flask(__name__)</p>
                            <p class="text-white"><span class="text-brand-purple">@app.route</span>(<span class="text-emerald-400">"/api/analytics"</span>)</p>
                            <p class="text-brand-purple">def <span class="text-brand-accent">get_metrics</span>():</p>
                            <p class="pl-4 text-gray-400">return jsonify(ANALYTICS_DATA)</p>
                            <p class="text-brand-purple">if <span class="text-white">__name__ ==</span> <span class="text-brand-emerald">'__main__'</span>:</p>
                            <p class="pl-4 text-brand-emerald">app.run(debug=True, port=5000)</p>
                        </div>
                        <div class="border-t border-gray-700/60 pt-3 flex justify-between items-center">
                            <span class="text-[10px] text-gray-500">Host: 127.0.0.1:5000</span>
                            <span class="text-brand-emerald animate-pulse flex items-center gap-1">
                                <span class="w-1.5 h-1.5 rounded-full bg-brand-emerald"></span> Online
                            </span>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </header>

    <!-- About Section -->
    <section id="about" class="py-20 bg-brand-dark/40 border-t border-gray-900">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="grid grid-cols-1 lg:grid-cols-12 gap-12 items-center">
                <!-- Left Sidebar Contact info -->
                <div class="lg:col-span-5 relative">
                    <div class="bg-brand-card rounded-3xl p-8 border border-gray-800 space-y-6 relative z-10">
                        <h3 class="text-2xl font-bold text-white">Ali Haider</h3>
                        <p class="text-sm text-brand-accent font-mono font-semibold">Python Backend Developer & Analytics Expert</p>
                        <p class="text-gray-400 leading-relaxed text-sm">
                            I construct performant backend layers, automate repetitive tasks, setup robust Power BI reporting mechanisms, and engineer high-quality responsive WordPress templates.
                        </p>
                        <div class="space-y-4 pt-4 border-t border-gray-800/80">
                            <div class="flex items-center gap-3">
                                <div class="w-10 h-10 rounded-xl bg-brand-accent/10 flex items-center justify-center text-brand-accent">
                                    <i class="fa-regular fa-envelope"></i>
                                </div>
                                <div>
                                    <div class="text-xs text-gray-500 uppercase font-mono">Email Address</div>
                                    <a href="mailto:explainerch10@gmail.com" class="text-sm text-white hover:text-brand-accent transition">explainerch10@gmail.com</a>
                                </div>
                            </div>
                            <div class="flex items-center gap-3">
                                <div class="w-10 h-10 rounded-xl bg-brand-purple/10 flex items-center justify-center text-brand-purple">
                                    <i class="fab fa-instagram"></i>
                                </div>
                                <div>
                                    <div class="text-xs text-gray-500 uppercase font-mono">Instagram</div>
                                    <a href="https://instagram.com/alihaider942" target="_blank" class="text-sm text-white hover:text-brand-purple transition">@alihaider942</a>
                                </div>
                            </div>
                            <div class="flex items-center gap-3">
                                <div class="w-10 h-10 rounded-xl bg-brand-emerald/10 flex items-center justify-center text-brand-emerald">
                                    <i class="fab fa-whatsapp"></i>
                                </div>
                                <div>
                                    <div class="text-xs text-gray-500 uppercase font-mono">WhatsApp</div>
                                    <a href="https://wa.me/923096088778" target="_blank" class="text-sm text-white hover:text-brand-emerald transition">+92 309 6088778</a>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Right Quick Bullet points -->
                <div class="lg:col-span-7 space-y-6">
                    <span class="text-brand-accent font-mono text-sm tracking-wider uppercase font-semibold">The Core Stack</span>
                    <h3 class="text-3xl sm:text-4xl font-bold text-white">Full-Stack engineering meets custom data modeling.</h3>
                    <p class="text-gray-400 leading-relaxed">
                        Rather than working with multiple independent specialists, you benefit from a unified roadmap. My pipeline ensures your web platform gathers correct analytical events and pipelines them seamlessly to robust reporting databases.
                    </p>
                    <div class="grid grid-cols-1 sm:grid-cols-2 gap-4 pt-4">
                        <div class="p-4 rounded-xl bg-gray-900/50 border border-gray-800/80 hover:border-brand-accent/30 transition">
                            <h4 class="font-bold text-white flex items-center gap-2 mb-2">
                                <i class="fab fa-python text-brand-accent"></i> Core Python
                            </h4>
                            <p class="text-gray-400 text-xs">Flask/FastAPI, web scrapers, dynamic cron-jobs, API backends, and rapid logic scripting.</p>
                        </div>
                        <div class="p-4 rounded-xl bg-gray-900/50 border border-gray-800/80 hover:border-brand-purple/30 transition">
                            <h4 class="font-bold text-white flex items-center gap-2 mb-2">
                                <i class="fa-solid fa-microchip text-brand-purple"></i> AI & Automation
                            </h4>
                            <p class="text-gray-400 text-xs">Integrating OpenAI API layers, webhooks, dynamic lead processors, and automated pipelines.</p>
                        </div>
                        <div class="p-4 rounded-xl bg-gray-900/50 border border-gray-800/80 hover:border-brand-emerald/30 transition">
                            <h4 class="font-bold text-white flex items-center gap-2 mb-2">
                                <i class="fa-solid fa-chart-simple text-brand-emerald"></i> Power BI / Data Science
                            </h4>
                            <p class="text-gray-400 text-xs">Transforming raw SQL/JSON variables into dynamic interactive visualizations with clean DAX logic.</p>
                        </div>
                        <div class="p-4 rounded-xl bg-gray-900/50 border border-gray-800/80 hover:border-brand-orange/30 transition">
                            <h4 class="font-bold text-white flex items-center gap-2 mb-2">
                                <i class="fab fa-wordpress text-brand-orange"></i> WordPress Tech
                            </h4>
                            <p class="text-gray-400 text-xs">Theme optimization, Elementor configuration, shopping cart extensions, speed tuning.</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Skills Section -->
    <section id="skills" class="py-20 bg-brand-dark relative">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
            <div class="text-center space-y-4 mb-16">
                <span class="text-brand-purple font-mono text-sm tracking-wider uppercase font-semibold">Skills Inventory</span>
                <h3 class="text-3xl sm:text-4xl font-extrabold text-white">Full-Spectrum Competency</h3>
                <p class="text-gray-400 max-w-2xl mx-auto text-sm sm:text-base">
                    Equipped with deep hands-on expertise across modern frameworks, analytical toolsets, and workflow automation.
                </p>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
                <!-- Python Skill Card -->
                <div class="bg-brand-card rounded-2xl p-6 border border-gray-800 hover:border-brand-accent/40 shadow-xl transition-all duration-300 group">
                    <div class="w-12 h-12 rounded-xl bg-brand-accent/10 flex items-center justify-center text-brand-accent mb-6 text-xl">
                        <i class="fab fa-python"></i>
                    </div>
                    <h4 class="text-lg font-bold text-white mb-2">Python Developer</h4>
                    <p class="text-gray-400 text-xs mb-6 leading-relaxed">Developing robust server applications, data cleaning, automated web manipulation & utility scrapers.</p>
                    <div class="space-y-4">
                        <div>
                            <div class="flex justify-between text-xs mb-1">
                                <span class="text-gray-300">FastAPI & Flask</span>
                                <span class="text-brand-accent font-mono font-bold">90%</span>
                            </div>
                            <div class="w-full bg-gray-800 h-1.5 rounded-full overflow-hidden">
                                <div class="bg-brand-accent h-full rounded-full" style="width: 90%"></div>
                            </div>
                        </div>
                        <div>
                            <div class="flex justify-between text-xs mb-1">
                                <span class="text-gray-300">Scripting & Scrapers</span>
                                <span class="text-brand-accent font-mono font-bold">95%</span>
                            </div>
                            <div class="w-full bg-gray-800 h-1.5 rounded-full overflow-hidden">
                                <div class="bg-brand-accent h-full rounded-full" style="width: 95%"></div>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- AI Automation Card -->
                <div class="bg-brand-card rounded-2xl p-6 border border-gray-800 hover:border-brand-purple/40 shadow-xl transition-all duration-300 group">
                    <div class="w-12 h-12 rounded-xl bg-brand-purple/10 flex items-center justify-center text-brand-purple mb-6 text-xl">
                        <i class="fa-solid fa-robot"></i>
                    </div>
                    <h4 class="text-lg font-bold text-white mb-2">AI Automation</h4>
                    <p class="text-gray-400 text-xs mb-6 leading-relaxed">Designing end-to-end intelligent integrations connecting APIs, CRM software, and custom Large Language Models.</p>
                    <div class="space-y-4">
                        <div>
                            <div class="flex justify-between text-xs mb-1">
                                <span class="text-gray-300">LLM Integrations</span>
                                <span class="text-brand-purple font-mono font-bold">92%</span>
                            </div>
                            <div class="w-full bg-gray-800 h-1.5 rounded-full overflow-hidden">
                                <div class="bg-brand-purple h-full rounded-full" style="width: 92%"></div>
                            </div>
                        </div>
                        <div>
                            <div class="flex justify-between text-xs mb-1">
                                <span class="text-gray-300">Make / Zapier Systems</span>
                                <span class="text-brand-purple font-mono font-bold">95%</span>
                            </div>
                            <div class="w-full bg-gray-800 h-1.5 rounded-full overflow-hidden">
                                <div class="bg-brand-purple h-full rounded-full" style="width: 95%"></div>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Power BI Data Scientist Card -->
                <div class="bg-brand-card rounded-2xl p-6 border border-gray-800 hover:border-brand-emerald/40 shadow-xl transition-all duration-300 group">
                    <div class="w-12 h-12 rounded-xl bg-brand-emerald/10 flex items-center justify-center text-brand-emerald mb-6 text-xl">
                        <i class="fa-solid fa-chart-column"></i>
                    </div>
                    <h4 class="text-lg font-bold text-white mb-2">Power BI & Data Science</h4>
                    <p class="text-gray-400 text-xs mb-6 leading-relaxed">Cleaning messy tables, constructing dynamic data relationships, and producing intuitive decision-making tools.</p>
                    <div class="space-y-4">
                        <div>
                            <div class="flex justify-between text-xs mb-1">
                                <span class="text-gray-300">DAX Equations</span>
                                <span class="text-brand-emerald font-mono font-bold">90%</span>
                            </div>
                            <div class="w-full bg-gray-800 h-1.5 rounded-full overflow-hidden">
                                <div class="bg-brand-emerald h-full rounded-full" style="width: 90%"></div>
                            </div>
                        </div>
                        <div>
                            <div class="flex justify-between text-xs mb-1">
                                <span class="text-gray-300">Data Modeling & SQL</span>
                                <span class="text-brand-emerald font-mono font-bold">85%</span>
                            </div>
                            <div class="w-full bg-gray-800 h-1.5 rounded-full overflow-hidden">
                                <div class="bg-brand-emerald h-full rounded-full" style="width: 85%"></div>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- WordPress Card -->
                <div class="bg-brand-card rounded-2xl p-6 border border-gray-800 hover:border-brand-orange/40 shadow-xl transition-all duration-300 group">
                    <div class="w-12 h-12 rounded-xl bg-brand-orange/10 flex items-center justify-center text-brand-orange mb-6 text-xl">
                        <i class="fab fa-wordpress-simple"></i>
                    </div>
                    <h4 class="text-lg font-bold text-white mb-2">WordPress Expert</h4>
                    <p class="text-gray-400 text-xs mb-6 leading-relaxed">Building fluid, beautiful websites using premium builders, custom HTML tweaks, and highly customized WooCommerce layers.</p>
                    <div class="space-y-4">
                        <div>
                            <div class="flex justify-between text-xs mb-1">
                                <span class="text-gray-300">Elementor & Builders</span>
                                <span class="text-brand-orange font-mono font-bold">98%</span>
                            </div>
                            <div class="w-full bg-gray-800 h-1.5 rounded-full overflow-hidden">
                                <div class="bg-brand-orange h-full rounded-full" style="width: 98%"></div>
                            </div>
                        </div>
                        <div>
                            <div class="flex justify-between text-xs mb-1">
                                <span class="text-gray-300">Performance Optimization</span>
                                <span class="text-brand-orange font-mono font-bold">92%</span>
                            </div>
                            <div class="w-full bg-gray-800 h-1.5 rounded-full overflow-hidden">
                                <div class="bg-brand-orange h-full rounded-full" style="width: 92%"></div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Interactive Dashboard Section (Power BI / Data Science Showcase) -->
    <section id="dashboard" class="py-20 bg-brand-dark/40 border-t border-b border-gray-950 relative">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
            <div class="text-center space-y-4 mb-12">
                <span class="text-brand-emerald font-mono text-sm tracking-wider uppercase font-semibold">Live Python REST API Integration</span>
                <h3 class="text-3xl sm:text-4xl font-extrabold text-white">Interactive Analytics Engine</h3>
                <p class="text-gray-400 max-w-2xl mx-auto text-sm sm:text-base">
                    This visualization dashboard is connected directly to a dynamic <strong>Python Flask backend server</strong>. Switch categories to fire actual asynchronous API requests.
                </p>
            </div>

            <!-- Custom Mock Power BI Panel -->
            <div class="bg-brand-card rounded-3xl border border-gray-800 shadow-2xl overflow-hidden animate-fade-in">
                <!-- Dashboard Top Bar -->
                <div class="bg-gray-900/60 border-b border-gray-800 p-4 sm:p-6 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
                    <div class="flex items-center gap-3">
                        <div class="w-3 h-3 rounded-full bg-brand-emerald animate-ping"></div>
                        <span class="font-mono text-xs text-gray-400 uppercase tracking-widest" id="api-status-badge">Endpoint: /api/analytics?category=all</span>
                    </div>
                    <!-- Interaction Filters -->
                    <div class="flex flex-wrap items-center gap-2" id="filter-container">
                        <span class="text-xs font-mono text-gray-400 mr-2">Category:</span>
                        <button onclick="updateDashboard('all')" id="btn-all" class="dashboard-filter-btn px-4 py-1.5 rounded-full text-xs font-medium bg-brand-accent text-white border border-brand-accent/30 transition-all duration-300">
                            All
                        </button>
                        <button onclick="updateDashboard('automation')" id="btn-automation" class="dashboard-filter-btn px-4 py-1.5 rounded-full text-xs font-medium bg-gray-800 hover:bg-gray-700 text-gray-300 border border-gray-700 transition-all duration-300">
                            AI Automation
                        </button>
                        <button onclick="updateDashboard('web')" id="btn-web" class="dashboard-filter-btn px-4 py-1.5 rounded-full text-xs font-medium bg-gray-800 hover:bg-gray-700 text-gray-300 border border-gray-700 transition-all duration-300">
                            Web Development
                        </button>
                    </div>
                </div>

                <!-- Live Metrics Grid -->
                <div class="p-6 sm:p-8 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
                    <!-- KPI Card 1 -->
                    <div class="p-5 rounded-2xl bg-brand-dark/50 border border-gray-800/80 hover:border-brand-accent/20 transition-all">
                        <span class="text-gray-400 text-xs font-medium block mb-1">Projects Delivered</span>
                        <div class="flex items-baseline gap-2">
                            <span id="kpi-delivered" class="text-3xl font-bold text-white font-mono">...</span>
                            <span class="text-xs text-brand-emerald font-medium"><i class="fa-solid fa-arrow-trend-up"></i> +12% MoM</span>
                        </div>
                    </div>
                    <!-- KPI Card 2 -->
                    <div class="p-5 rounded-2xl bg-brand-dark/50 border border-gray-800/80 hover:border-brand-purple/20 transition-all">
                        <span class="text-gray-400 text-xs font-medium block mb-1">Automated Work-hours</span>
                        <div class="flex items-baseline gap-2">
                            <span id="kpi-hours" class="text-3xl font-bold text-brand-purple font-mono">...</span>
                            <span class="text-xs text-brand-emerald font-medium"><i class="fa-solid fa-clock"></i> Saved</span>
                        </div>
                    </div>
                    <!-- KPI Card 3 -->
                    <div class="p-5 rounded-2xl bg-brand-dark/50 border border-gray-800/80 hover:border-brand-emerald/20 transition-all">
                        <span class="text-gray-400 text-xs font-medium block mb-1">Analytics Precision</span>
                        <div class="flex items-baseline gap-2">
                            <span id="kpi-precision" class="text-3xl font-bold text-brand-emerald font-mono">...</span>
                            <span class="text-xs text-brand-emerald font-medium"><i class="fa-solid fa-circle-check"></i> Clean</span>
                        </div>
                    </div>
                    <!-- KPI Card 4 -->
                    <div class="p-5 rounded-2xl bg-brand-dark/50 border border-gray-800/80 hover:border-brand-orange/20 transition-all">
                        <span class="text-gray-400 text-xs font-medium block mb-1">Satisfaction Rate</span>
                        <div class="flex items-baseline gap-2">
                            <span id="kpi-satisfaction" class="text-3xl font-bold text-brand-orange font-mono">...</span>
                            <span class="text-xs text-brand-orange font-medium"><i class="fa-solid fa-star"></i> 5/5 rated</span>
                        </div>
                    </div>
                </div>

                <!-- Visual Charts Area -->
                <div class="px-6 sm:px-8 pb-8 grid grid-cols-1 lg:grid-cols-12 gap-8">
                    <!-- Line Chart -->
                    <div class="lg:col-span-7 bg-brand-dark/40 rounded-2xl p-5 border border-gray-800">
                        <div class="flex items-center justify-between mb-4">
                            <h5 class="text-sm font-bold text-white uppercase font-mono tracking-wider">Productivity Cycles (2026)</h5>
                            <span class="text-xs text-brand-accent font-mono" id="line-latency">fetch: -- ms</span>
                        </div>
                        <div class="h-[250px] sm:h-[300px] flex items-center justify-center">
                            <canvas id="productivityChart"></canvas>
                        </div>
                    </div>

                    <!-- Doughnut Chart -->
                    <div class="lg:col-span-5 bg-brand-dark/40 rounded-2xl p-5 border border-gray-800">
                        <div class="flex items-center justify-between mb-4">
                            <h5 class="text-sm font-bold text-white uppercase font-mono tracking-wider">Dynamic Distribution</h5>
                            <span class="text-xs text-gray-400">By workflow hours</span>
                        </div>
                        <div class="h-[250px] sm:h-[300px] flex items-center justify-center">
                            <canvas id="distributionChart"></canvas>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Contact Section -->
    <section id="contact" class="py-20 bg-brand-dark relative">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
            <div class="max-w-4xl mx-auto bg-brand-card rounded-3xl border border-gray-800 overflow-hidden shadow-2xl">
                <div class="grid grid-cols-1 md:grid-cols-12">
                    
                    <!-- Left Sidebar Contact info -->
                    <div class="md:col-span-5 bg-gradient-to-br from-brand-accent/10 via-brand-purple/10 to-brand-emerald/10 p-8 sm:p-10 border-b md:border-b-0 md:border-r border-gray-800 flex flex-col justify-between">
                        <div class="space-y-6">
                            <span class="text-brand-accent font-mono text-sm tracking-wider uppercase font-semibold">Connect Now</span>
                            <h4 class="text-2xl sm:text-3xl font-extrabold text-white">Let's bring your tech roadmap to life.</h4>
                            <p class="text-gray-400 text-sm leading-relaxed">
                                Submit the interactive form or ping me directly. Backends and workflows are calculated instantaneously.
                            </p>
                        </div>
                        
                        <div class="space-y-4 pt-8 md:pt-0">
                            <a href="mailto:explainerch10@gmail.com" class="flex items-center gap-3 p-3 rounded-xl bg-brand-dark/60 hover:bg-brand-dark hover:border-brand-accent/40 border border-gray-800/80 transition group">
                                <div class="w-10 h-10 rounded-lg bg-brand-accent/20 flex items-center justify-center text-brand-accent text-sm">
                                    <i class="fa-regular fa-envelope"></i>
                                </div>
                                <div>
                                    <div class="text-[10px] text-gray-500 font-mono">SEND EMAIL</div>
                                    <div class="text-xs text-gray-300 font-medium group-hover:text-white">explainerch10@gmail.com</div>
                                </div>
                            </a>
                            
                            <a href="https://instagram.com/alihaider942" target="_blank" class="flex items-center gap-3 p-3 rounded-xl bg-brand-dark/60 hover:bg-brand-dark hover:border-brand-purple/40 border border-gray-800/80 transition group">
                                <div class="w-10 h-10 rounded-lg bg-brand-purple/20 flex items-center justify-center text-brand-purple text-sm">
                                    <i class="fab fa-instagram"></i>
                                </div>
                                <div>
                                    <div class="text-[10px] text-gray-500 font-mono">FOLLOW ON INSTAGRAM</div>
                                    <div class="text-xs text-gray-300 font-medium group-hover:text-white">@alihaider942</div>
                                </div>
                            </a>

                            <a href="https://wa.me/923096088778" target="_blank" class="flex items-center gap-3 p-3 rounded-xl bg-brand-dark/60 hover:bg-brand-dark hover:border-brand-emerald/40 border border-gray-800/80 transition group">
                                <div class="w-10 h-10 rounded-lg bg-brand-emerald/20 flex items-center justify-center text-brand-emerald text-sm">
                                    <i class="fab fa-whatsapp"></i>
                                </div>
                                <div>
                                    <div class="text-[10px] text-gray-500 font-mono">TEXT ON WHATSAPP</div>
                                    <div class="text-xs text-gray-300 font-medium group-hover:text-white">+923096088778</div>
                                </div>
                            </a>
                        </div>
                    </div>

                    <!-- Right interactive contact box form -->
                    <div class="md:col-span-7 p-8 sm:p-10">
                        <h4 class="text-xl font-bold text-white mb-6">Send an Instant Message</h4>
                        <form id="contactForm" onsubmit="handleContactSubmit(event)" class="space-y-4">
                            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                                <div>
                                    <label class="block text-xs font-medium text-gray-400 uppercase tracking-wider mb-2" for="user-name">Your Name</label>
                                    <input type="text" id="user-name" required class="w-full bg-brand-dark/50 border border-gray-800 focus:border-brand-accent rounded-xl px-4 py-3 text-sm text-white placeholder-gray-600 outline-none transition" placeholder="John Doe">
                                </div>
                                <div>
                                    <label class="block text-xs font-medium text-gray-400 uppercase tracking-wider mb-2" for="user-email">Your Email</label>
                                    <input type="email" id="user-email" required class="w-full bg-brand-dark/50 border border-gray-800 focus:border-brand-accent rounded-xl px-4 py-3 text-sm text-white placeholder-gray-600 outline-none transition" placeholder="john@example.com">
                                </div>
                            </div>
                            <div>
                                <label class="block text-xs font-medium text-gray-400 uppercase tracking-wider mb-2" for="user-subject">Subject</label>
                                <input type="text" id="user-subject" required class="w-full bg-brand-dark/50 border border-gray-800 focus:border-brand-accent rounded-xl px-4 py-3 text-sm text-white placeholder-gray-600 outline-none transition" placeholder="How can I help you?">
                            </div>
                            <div>
                                <label class="block text-xs font-medium text-gray-400 uppercase tracking-wider mb-2" for="user-message">Detailed Description</label>
                                <textarea id="user-message" rows="4" required class="w-full bg-brand-dark/50 border border-gray-800 focus:border-brand-accent rounded-xl px-4 py-3 text-sm text-white placeholder-gray-600 outline-none transition" placeholder="Describe the service framework or analytical visualization needs..."></textarea>
                            </div>
                            <button type="submit" id="submit-btn" class="w-full py-3.5 px-6 rounded-xl bg-gradient-to-r from-brand-accent to-brand-purple text-white font-bold text-sm tracking-wide shadow-glow-blue hover:opacity-95 transform active:scale-95 transition-all flex items-center justify-center gap-2">
                                <i class="fa-solid fa-paper-plane"></i> Send Dynamic Request
                            </button>
                        </form>
                        <!-- Inline Success Notification element -->
                        <div id="form-success" class="hidden mt-4 p-4 rounded-xl bg-emerald-500/10 border border-emerald-500/30 text-emerald-400 text-sm flex items-center gap-3">
                            <i class="fa-regular fa-circle-check text-base"></i>
                            <div>
                                <p class="font-bold">Python Server Accepted Submission!</p>
                                <p class="text-xs opacity-90" id="redirect-desc">Redirecting you to WhatsApp...</p>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer class="bg-brand-dark/80 border-t border-gray-900 py-12">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex flex-col md:flex-row items-center justify-between gap-6 text-center md:text-left">
                <div>
                    <span class="text-base font-bold text-white font-mono tracking-widest uppercase">&lt;Ali Haider /&gt;</span>
                    <p class="text-xs text-gray-500 mt-1">Python Backend Developer | WordPress Specialist | Power BI Specialist</p>
                </div>
                <div class="flex flex-wrap justify-center gap-6">
                    <a href="#about" class="text-sm text-gray-400 hover:text-white transition">About</a>
                    <a href="#skills" class="text-sm text-gray-400 hover:text-white transition">Skills</a>
                    <a href="#dashboard" class="text-sm text-gray-400 hover:text-white transition">API Metrics</a>
                    <a href="#contact" class="text-sm text-gray-400 hover:text-white transition">Contact</a>
                </div>
            </div>
            <div class="border-t border-gray-900 mt-8 pt-8 flex flex-col sm:flex-row items-center justify-between gap-4">
                <p class="text-xs text-gray-600">&copy; 2026 Ali Haider. All rights reserved. Serviced via Flask Framework.</p>
                <div class="flex items-center gap-4 text-gray-500 text-sm">
                    <a href="https://instagram.com/alihaider942" target="_blank" class="hover:text-brand-purple transition"><i class="fab fa-instagram"></i></a>
                    <a href="https://wa.me/923096088778" target="_blank" class="hover:text-brand-emerald transition"><i class="fab fa-whatsapp"></i></a>
                    <a href="mailto:explainerch10@gmail.com" class="hover:text-brand-accent transition"><i class="fa-regular fa-envelope"></i></a>
                </div>
            </div>
        </div>
    </footer>

    <script>
        // Interactive Mobile Menu Toggle
        const mobileBtn = document.getElementById('mobile-menu-btn');
        const mobileMenu = document.getElementById('mobile-menu');

        mobileBtn.addEventListener('click', () => {
            mobileMenu.classList.toggle('hidden');
        });

        // Close mobile menu on clicking any link
        const mobileLinks = mobileMenu.querySelectorAll('a');
        mobileLinks.forEach(link => {
            link.addEventListener('click', () => {
                mobileMenu.classList.add('hidden');
            });
        });

        // Initialize Dynamic Typing Roles on Hero
        document.addEventListener('DOMContentLoaded', () => {
            new Typed('#typed-roles', {
                strings: [
                    'Python Developer.',
                    'WordPress Specialist.',
                    'Power BI Data Scientist.',
                    'AI Automation Engineer.'
                ],
                typeSpeed: 60,
                backSpeed: 40,
                backDelay: 1500,
                loop: true
            });
        });

        // Initialize Charts with default structures (Datasets will load dynamically via Python Fetch API)
        let productivityChart, distributionChart;

        function initCharts() {
            const ctxLine = document.getElementById('productivityChart').getContext('2d');
            productivityChart = new Chart(ctxLine, {
                type: 'line',
                data: {
                    labels: [],
                    datasets: [{
                        label: 'Projects Completed (Cumulative)',
                        data: [],
                        borderColor: '#3B82F6',
                        backgroundColor: 'rgba(59, 130, 246, 0.1)',
                        fill: true,
                        tension: 0.4,
                        borderWidth: 3,
                        pointRadius: 4,
                        pointBackgroundColor: '#FFFFFF'
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        legend: { display: false }
                    },
                    scales: {
                        y: {
                            grid: { color: 'rgba(255, 255, 255, 0.05)' },
                            ticks: { color: '#9CA3AF', font: { family: 'JetBrains Mono' } }
                        },
                        x: {
                            grid: { display: false },
                            ticks: { color: '#9CA3AF', font: { family: 'JetBrains Mono' } }
                        }
                    }
                }
            });

            const ctxDoughnut = document.getElementById('distributionChart').getContext('2d');
            distributionChart = new Chart(ctxDoughnut, {
                type: 'doughnut',
                data: {
                    labels: [],
                    datasets: [{
                        data: [],
                        backgroundColor: [
                            '#8B5CF6', 
                            '#3B82F6', 
                            '#10B981', 
                        ],
                        borderWidth: 2,
                        borderColor: '#161D30'
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        legend: {
                            position: 'bottom',
                            labels: {
                                color: '#9CA3AF',
                                font: { family: 'Inter', size: 11 },
                                boxWidth: 12
                            }
                        }
                    }
                }
            });
            
            // Trigger initial async fetch to fetch portfolio statistics from Python
            updateDashboard('all');
        }

        // ASYNC FETCH: Get data live from Python backend API
        async function updateDashboard(category) {
            const startTime = performance.now();
            
            // Update active endpoint badge
            document.getElementById('api-status-badge').textContent = `Endpoint: /api/analytics?category=${category}`;

            // Update Filter Button styles in DOM
            const buttons = document.querySelectorAll('.dashboard-filter-btn');
            buttons.forEach(btn => {
                btn.className = "dashboard-filter-btn px-4 py-1.5 rounded-full text-xs font-medium bg-gray-800 hover:bg-gray-700 text-gray-300 border border-gray-700 transition-all duration-300";
            });

            const activeBtn = document.getElementById(`btn-${category}`);
            if (activeBtn) {
                if (category === 'all') activeBtn.className = "dashboard-filter-btn px-4 py-1.5 rounded-full text-xs font-medium bg-brand-accent text-white border border-brand-accent/30 transition-all duration-300";
                if (category === 'automation') activeBtn.className = "dashboard-filter-btn px-4 py-1.5 rounded-full text-xs font-medium bg-brand-purple text-white border border-brand-purple/30 transition-all duration-300";
                if (category === 'web') activeBtn.className = "dashboard-filter-btn px-4 py-1.5 rounded-full text-xs font-medium bg-brand-emerald text-white border border-brand-emerald/30 transition-all duration-300";
            }

            try {
                // Fetch query parameters from Flask server route
                const response = await fetch(`/api/analytics?category=${category}`);
                const data = await response.json();

                const endTime = performance.now();
                document.getElementById('line-latency').textContent = `api latency: ${(endTime - startTime).toFixed(1)} ms`;

                // Set KPIs returned from Python
                document.getElementById('kpi-delivered').textContent = data.kpiDelivered;
                document.getElementById('kpi-hours').textContent = data.kpiHours;
                document.getElementById('kpi-precision').textContent = data.kpiPrecision;
                document.getElementById('kpi-satisfaction').textContent = data.kpiSatisfaction;

                // Bind response data structures to Chart configurations
                productivityChart.data.labels = data.lineLabels;
                productivityChart.data.datasets[0].data = data.lineData;
                
                if(category === 'automation') {
                    productivityChart.data.datasets[0].borderColor = '#8B5CF6';
                    productivityChart.data.datasets[0].backgroundColor = 'rgba(139, 92, 246, 0.1)';
                } else if (category === 'web') {
                    productivityChart.data.datasets[0].borderColor = '#10B981';
                    productivityChart.data.datasets[0].backgroundColor = 'rgba(16, 185, 129, 0.1)';
                } else {
                    productivityChart.data.datasets[0].borderColor = '#3B82F6';
                    productivityChart.data.datasets[0].backgroundColor = 'rgba(59, 130, 246, 0.1)';
                }
                productivityChart.update();

                distributionChart.data.labels = data.doughnutLabels;
                distributionChart.data.datasets[0].data = data.doughnutData;
                if (category === 'automation') {
                    distributionChart.data.datasets[0].backgroundColor = ['#8B5CF6', '#1F2937'];
                } else if (category === 'web') {
                    distributionChart.data.datasets[0].backgroundColor = ['#F59E0B', '#3B82F6', '#10B981'];
                } else {
                    distributionChart.data.datasets[0].backgroundColor = ['#8B5CF6', '#3B82F6', '#10B981'];
                }
                distributionChart.update();

            } catch (err) {
                console.error("Failed to query Python Flask API statistics:", err);
            }
        }

        // Initialize application visualizers
        window.onload = function() {
            initCharts();
        };

        // Handle dynamic Lead processing through Python Backend route
        async function handleContactSubmit(event) {
            event.preventDefault();
            
            const payload = {
                name: document.getElementById('user-name').value,
                email: document.getElementById('user-email').value,
                subject: document.getElementById('user-subject').value,
                message: document.getElementById('user-message').value
            };

            const submitBtn = document.getElementById('submit-btn');
            submitBtn.disabled = true;
            submitBtn.textContent = "Processing Lead with Python Backend...";

            try {
                // Post form payload to python REST endpoint
                const response = await fetch('/api/contact', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(payload)
                });
                const result = await response.json();

                if (result.status === "success") {
                    // Show beautiful status block containing the python redirection target
                    const successBox = document.getElementById('form-success');
                    successBox.classList.remove('hidden');
                    
                    setTimeout(() => {
                        window.open(result.whatsapp_url, '_blank');
                        document.getElementById('contactForm').reset();
                        successBox.classList.add('hidden');
                        submitBtn.disabled = false;
                        submitBtn.innerHTML = `<i class="fa-solid fa-paper-plane"></i> Send Dynamic Request`;
                    }, 2000);
                }
            } catch (err) {
                console.error("Form transmission fault: ", err);
                submitBtn.disabled = false;
                submitBtn.innerHTML = `<i class="fa-solid fa-paper-plane"></i> Try Again`;
            }
        }
    </script>
</body>
</html>
"""

# App routes setup
@app.route('/')
def home():
    """Renders the HTML Portfolio containing interactive Javascript fetch blocks."""
    return render_template_string(PORTFOLIO_HTML)

@app.route('/api/analytics', methods=['GET'])
def get_analytics():
    """
    Python GET API Endpoint:
    Returns clean JSON data slices based on requested filters.
    """
    category = request.args.get('category', 'all')
    if category not in ANALYTICS_DATA:
        category = 'all'
    return jsonify(ANALYTICS_DATA[category])

@app.route('/api/contact', methods=['POST'])
def handle_contact():
    """
    Python POST API Endpoint:
    Receives contact requests, logs them in our back-end database,
    and returns an automated custom WhatsApp Deep-Link safely formatted.
    """
    data = request.get_json() or {}
    name = data.get('name', 'Client')
    email = data.get('email', 'N/A')
    subject = data.get('subject', 'Consulting')
    message = data.get('message', '')

    # Log/Save the incoming lead into Python Memory Database
    CONTACTS_DATABASE.append({
        "name": name,
        "email": email,
        "subject": subject,
        "message": message
    })

    # Prepare automatic redirect URL to WhatsApp
    formatted_msg = f"Hi Ali! I am {name} ({email}).\\n\\nSubject: *{subject}*\\n\\nMessage: {message}"
    encoded_msg = urllib.parse.quote(formatted_msg)
    whatsapp_redirect_url = f"https://wa.me/923096088778?text={encoded_msg}"

    return jsonify({
        "status": "success",
        "message": "Lead received, saved, and processed by Flask Backend",
        "whatsapp_url": whatsapp_redirect_url
    })

if __name__ == '__main__':
    # Starts the local development web server
    app.run(host='0.0.0.0', port=5000, debug=True)