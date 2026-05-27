// Interactive Application logic for AI-Based Premium Customer Identification System Dashboard

document.addEventListener('DOMContentLoaded', () => {
    // 1. Initialize Dates and UI variables
    const dateEl = document.getElementById('current-date');
    if (dateEl) {
        const d = new Date();
        const options = { month: 'long', year: 'numeric' };
        dateEl.textContent = d.toLocaleDateString('en-US', options);
    }

    // Load data from compiled source data.js
    // If for some reason mallCustomerData is not loaded, we set fallback mock structure
    const data = window.mallCustomerData || { kpis: [], customers: [] };
    
    // Tab State Management
    setupTabs();
    
    // Setup Chart.js charts
    let scatterChart = setupScatterChart(data.customers);
    let barChart = setupBarChart(data.kpis);
    
    // Persona Panel Interactions
    setupPersonaDetailPanel(data.kpis);
    
    // Business Playbook Tab Actions
    setupPlaybookStrategyPanel();
    
    // Table Explorer pagination and filtering
    setupTableExplorer(data.customers);
});

// Tab Switching Mechanism
function setupTabs() {
    const navItems = document.querySelectorAll('.nav-item');
    const tabPanes = document.querySelectorAll('.tab-pane');

    navItems.forEach(item => {
        item.addEventListener('click', (e) => {
            e.preventDefault();
            const tabId = item.getAttribute('data-tab');
            
            navItems.forEach(i => i.classList.remove('active'));
            tabPanes.forEach(pane => pane.classList.remove('active'));
            
            item.classList.add('active');
            const targetPane = document.getElementById(`tab-${tabId}`);
            if (targetPane) targetPane.classList.add('active');
            
            // Trigger chart update in case of display toggle
            window.dispatchEvent(new Event('resize'));
        });
    });
}

// Chart.js: Bar Chart showing cluster sizes
function setupBarChart(kpis) {
    const ctx = document.getElementById('summaryBarChart');
    if (!ctx) return null;
    
    // Sort KPIs by count
    const sortedKpis = [...kpis].sort((a, b) => b.Count - a.Count);
    
    const labels = sortedKpis.map(k => k.Persona);
    const counts = sortedKpis.map(k => k.Count);
    
    // Match colors
    const colors = sortedKpis.map(k => {
        if (k.Persona === "Premium Customers") return "#0ca678";
        if (k.Persona === "Conservative Buyers") return "#f59f00";
        if (k.Persona === "Young Spenders") return "#f03e3e";
        if (k.Persona === "Budget Customers") return "#5c7cfa";
        return "#868e96"; // Standard
    });

    return new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                label: 'Customer Volume',
                data: counts,
                backgroundColor: colors,
                borderWidth: 0,
                borderRadius: 6
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false },
                tooltip: {
                    backgroundColor: 'rgba(11, 15, 25, 0.95)',
                    titleColor: '#fff',
                    bodyColor: '#cbd5e1',
                    borderColor: 'rgba(255, 255, 255, 0.08)',
                    borderWidth: 1
                }
            },
            scales: {
                x: {
                    grid: { display: false },
                    ticks: { color: '#64748b', font: { family: 'Inter' } }
                },
                y: {
                    grid: { color: 'rgba(255, 255, 255, 0.04)' },
                    ticks: { color: '#64748b', font: { family: 'Inter' } }
                }
            }
        }
    });
}

// Chart.js: Interactive 2D Scatter Chart
function setupScatterChart(customers) {
    const ctx = document.getElementById('interactiveScatterChart');
    if (!ctx) return null;

    // Group customer points by Persona
    const personaGroups = {};
    customers.forEach(c => {
        if (!personaGroups[c.Persona]) {
            personaGroups[c.Persona] = [];
        }
        personaGroups[c.Persona].push({
            x: c['Annual Income (k$)'],
            y: c['Spending Score (1-100)'],
            id: c.CustomerID,
            age: c.Age,
            gender: c.Gender
        });
    });

    const datasetConfig = {
        "Premium Customers": { color: "#0ca678", label: "Premium Customers" },
        "Conservative Buyers": { color: "#f59f00", label: "Conservative Buyers" },
        "Young Spenders": { color: "#f03e3e", label: "Young Spenders" },
        "Budget Customers": { color: "#5c7cfa", label: "Budget Customers" },
        "Standard Spenders": { color: "#868e96", label: "Standard Spenders" }
    };

    const datasets = Object.keys(datasetConfig).map(p => {
        return {
            label: datasetConfig[p].label,
            data: personaGroups[p] || [],
            backgroundColor: datasetConfig[p].color,
            pointRadius: 6,
            pointHoverRadius: 8,
            borderWidth: 1,
            borderColor: 'white'
        };
    });

    return new Chart(ctx, {
        type: 'scatter',
        data: { datasets: datasets },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    labels: { color: '#cbd5e1', font: { family: 'Inter', size: 11 } }
                },
                tooltip: {
                    backgroundColor: 'rgba(11, 15, 25, 0.95)',
                    titleColor: '#fff',
                    bodyColor: '#cbd5e1',
                    borderColor: 'rgba(255, 255, 255, 0.08)',
                    borderWidth: 1,
                    callbacks: {
                        title: (items) => {
                            const p = items[0].dataset.label;
                            return `Segment: ${p}`;
                        },
                        label: (context) => {
                            const pt = context.raw;
                            return [
                                `Customer ID: #${pt.id}`,
                                `Gender/Age: ${pt.gender}, ${pt.age} yrs`,
                                `Annual Income: $${pt.x}k`,
                                `Spending Score: ${pt.y}/100`
                            ];
                        }
                    }
                }
            },
            scales: {
                x: {
                    title: { display: true, text: 'Annual Income (k$)', color: '#a5b4fc', font: { family: 'Outfit', size: 12 } },
                    grid: { color: 'rgba(255, 255, 255, 0.04)' },
                    ticks: { color: '#64748b' }
                },
                y: {
                    title: { display: true, text: 'Spending Score (1-100)', color: '#a5b4fc', font: { family: 'Outfit', size: 12 } },
                    grid: { color: 'rgba(255, 255, 255, 0.04)' },
                    ticks: { color: '#64748b' }
                }
            }
        }
    });
}

// Dynamic Persona Panel Updates
const PERSONA_PROFILES = {
    "Premium Customers": {
        tag: "PREMIUM TIER",
        tagline: '"Wealthy, loyal, and highly engaged trend-setters."',
        avatar: "⭐",
        desc: "Premium Customers represent the crown jewel of our retail ecosystem. These individuals have high disposable incomes coupled with an extremely active relationship with our brand. They are highly responsive to new arrivals, premium brand placements, and luxury tier events. Age-wise, they are predominantly in their mid-to-late 30s, reflecting established careers and active lifestyle spending.",
        value: "While constituting just under 20% of the customer count, they account for 30.3% of total potential purchasing power. Focusing marketing resources on retaining this segment yields the highest return on investment. Keeping them engaged prevents churn to luxury competitors."
    },
    "Conservative Buyers": {
        tag: "LATENT WEALTH",
        tagline: '"High earnings but extremely selective spending behaviors."',
        avatar: "💼",
        desc: "Conservative Buyers possess substantial financial resources, earning high annual salaries, yet their store spending remains low. They are typically older, career-established professionals (average age 45) who view spending pragmatically. They are not influenced by flashy trends or high-pressure advertising, preferring durability, utility, and long-term brand reputation.",
        value: "This group represents our largest untapped market opportunity. Converting even 10% of their latent purchasing capacity by offering tailored value propositions, utility arguments, or professional tier accounts would drive significant margin expansion."
    },
    "Young Spenders": {
        tag: "HIGH ENGAGEMENT",
        tagline: '"High-spend impulse shoppers with starter incomes."',
        avatar: "⚡",
        desc: "Young Spenders are highly trend-conscious, active mall shoppers who have low current incomes but extremely high spending scores. Representing predominantly young consumers (early 20s), they shop for immediate gratification, status symbols, and social validation. They are heavy social media users and highly susceptible to peer influence, viral micro-influencers, and instant trends.",
        value: "Young Spenders drive our store foot-traffic and organic brand advocacy on digital platforms. While their current ticket values are capped by entry-level salaries, they are our future premium customers. High-impact, low-cost marketing maintains their strong brand connection."
    },
    "Budget Customers": {
        tag: "COST CONSCIOUS",
        tagline: '"Frugal, highly price-sensitive utility shoppers."',
        avatar: "🏷️",
        desc: "Budget Customers exhibit both low incomes and low spending metrics. They shop primarily for essentials, focusing heavily on value, discounts, and clear promotions. They rarely buy impulse items, and their store visits are highly deliberate and calculated. Demographic average age stands in the early 40s.",
        value: "While their financial capacity is low, they play a steady role in volume-driven sales and inventory clearance. They should be addressed with automation and low-cost marketing channels (e.g., standard newsletters) to avoid eroding operating margins."
    },
    "Standard Spenders": {
        tag: "CORE VOLUME",
        tagline: '"The dependable, middle-class mainstream base."',
        avatar: "👥",
        desc: "Standard Spenders represent the largest cluster, acting as the structural baseline of retail revenue. They exhibit moderate incomes and moderate spending behaviors. They are highly sensible buyers who respond to moderate promotions, standard holiday sales, and standard loyalty program points.",
        value: "Representing over 40% of our customer count, they provide predictable, recurring baseline revenue. Small incremental improvements in their basket size (e.g., cross-selling standard items) have massive scale effects across the enterprise."
    }
};

function setupPersonaDetailPanel(kpis) {
    const btns = document.querySelectorAll('.persona-btn');
    if (!btns.length) return;

    btns.forEach(btn => {
        btn.addEventListener('click', () => {
            // Remove active from all buttons
            btns.forEach(b => b.classList.remove('active'));
            // Add to clicked
            btn.classList.add('active');

            const personaName = btn.getAttribute('data-persona');
            const profile = PERSONA_PROFILES[personaName];
            const kpi = kpis.find(k => k.Persona === personaName) || {
                Count: 0, Avg_Age: 0, Avg_Income: 0, Avg_Spending: 0, Revenue_Contribution_Pct: 0
            };

            // Update DOM
            const detailBadge = document.getElementById('detail-badge');
            const detailName = document.getElementById('detail-name');
            const detailTagline = document.getElementById('detail-tagline');
            const detailAvatar = document.getElementById('detail-avatar');
            const detailIncome = document.getElementById('detail-income');
            const detailSpending = document.getElementById('detail-spending');
            const detailAge = document.getElementById('detail-age');
            const detailShare = document.getElementById('detail-share');
            const detailDesc = document.getElementById('detail-desc');
            const detailValue = document.getElementById('detail-value');

            if (detailBadge) {
                detailBadge.textContent = profile.tag;
                // Update badge color class
                detailBadge.style.color = getPersonaColor(personaName);
                detailBadge.style.backgroundColor = getPersonaColor(personaName) + "18";
            }
            if (detailName) detailName.textContent = personaName;
            if (detailTagline) detailTagline.textContent = profile.tagline;
            if (detailAvatar) detailAvatar.textContent = profile.avatar;
            
            if (detailIncome) detailIncome.textContent = `$${kpi.Avg_Income.toFixed(1)}k`;
            if (detailSpending) detailSpending.textContent = `${kpi.Avg_Spending.toFixed(1)} / 100`;
            if (detailAge) detailAge.textContent = `${kpi.Avg_Age.toFixed(1)} Years`;
            if (detailShare) detailShare.textContent = `${kpi.Revenue_Contribution_Pct.toFixed(1)}%`;
            
            if (detailDesc) detailDesc.textContent = profile.desc;
            if (detailValue) detailValue.innerHTML = profile.value.replace(
                /(\d+\.\d+%)/g, '<strong>$1</strong>'
            );
        });
    });
}

function getPersonaColor(persona) {
    if (persona === "Premium Customers") return "#0ca678";
    if (persona === "Conservative Buyers") return "#f59f00";
    if (persona === "Young Spenders") return "#f03e3e";
    if (persona === "Budget Customers") return "#5c7cfa";
    return "#868e96";
}

// Business Strategy Panel Toggle
const PLAYBOOK_CONTENT = {
    "Premium Customers": {
        loyalty: "Implement an exclusive, invitation-only 'Platinum Elite' rewards club. Offer concierge services, early pre-releases, and premium perks. Do not focus on point-accumulation or cashback discounts; focus instead on exclusivity, priority, and experiential rewards like free premium home delivery, personal shopping assistants, and private store viewings.",
        discount: "Avoid generic or high-percentage clearance discounts. Instead, deploy 'Value-Add Bundling' and 'Prestige Rewards' (e.g., 'Spend $300 and receive an artisan leather pouch'). Premium customers perceive standard discounts as a reduction in brand value. Leverage premium luxury bundling to increase average ticket size without diluting brand prestige.",
        marketing: "Deploy targeted hyper-personalized emails showcasing new seasonal collections, luxury designer collaborations, and private boutique showcases. Utilize predictive AI to recommend items that match their previous high-end purchases, focusing copy on brand heritage, high-quality materials, and exclusive craftsmanship."
    },
    "Conservative Buyers": {
        loyalty: "Introduce a 'Premium Quality & Warranty Membership' that focuses on product protection, customer services, and utility benefits rather than point-accrual. Offer trade-in upgrades and complimentary maintenance or product cleaning sessions that validate their long-term investment.",
        discount: "Create sophisticated 'Volume/Value Arbitrage' campaigns (e.g., 'Invest in standard wardrobe staples and get 15% off bundles'). Focus promotion copy around high quality-to-cost metrics and return on investment, which appeals to their pragmatic and logical spending patterns.",
        marketing: "Reach out via professional channels or detailed catalog mailers. Copy should be informational, objective, and emphasize longevity, durability, and craftsmanship. Highlight customer testimonials, materials breakdown (e.g., 100% fine cotton), and utility guarantees."
    },
    "Young Spenders": {
        loyalty: "Design a gamified, mobile-first rewards model integrated with social apps. Offer badges, instant tier rewards, social recognition, and referral credits that keep them constantly engaged with active digital loops.",
        discount: "Execute high-impact 'Limited Time Flash Sales' and 'FOMO (Fear Of Missing Out) Discounts' via mobile push notifications. Leverage 'Buy Now, Pay Later' (BNPL) payment services to lower buying friction for high-price items.",
        marketing: "Deploy heavy influencer-led, visual-heavy social ads (Instagram, TikTok, YouTube). Focus heavily on micro-trends, trendy style selections, and user-generated content. Use energetic, lifestyle-centric copy with dynamic video components."
    },
    "Budget Customers": {
        loyalty: "Provide a simple, zero-fee 'Points for Cashback' card. Reward regular basic purchases with immediate, transparent utility rewards. Focus on providing cost savings on essentials.",
        discount: "Deploy direct, aggressive price cuts, clearance discounts, and 'Buy One Get One Free' (BOGO) promotions. Create clearance zones in stores and display clear retail price savings (e.g., 'Save $40 Today!').",
        marketing: "Send standard automated email newsletters outlining upcoming major markdown events, discount coupon codes, and clearance dates. Avoid expensive direct-mail channels; keep marketing completely digital and low-cost to protect operating margins."
    },
    "Standard Spenders": {
        loyalty: "Maintain a standard point-based loyalty club where points convert into product rewards or tier upgrades. Build engagement by offering birthday rewards and standard double-point weekends.",
        discount: "Apply balanced, seasonal discounts (e.g., 20% off during key holidays) and cross-category bundling discounts (e.g., 'Buy a shirt, get 30% off trousers'). Use moderate pricing strategies to drive predictable basket growth.",
        marketing: "Deliver weekly curated newsletters containing new trends, holiday outfit guides, and personalized product recommendations based on mid-tier category trends. Focus copy on quality, style, and everyday comfort."
    }
};

function setupPlaybookStrategyPanel() {
    const tabs = document.querySelectorAll('.seg-tab');
    if (!tabs.length) return;

    tabs.forEach(tab => {
        tab.addEventListener('click', () => {
            tabs.forEach(t => t.classList.remove('active'));
            tab.classList.add('active');

            const strategyName = tab.getAttribute('data-strategy');
            const content = PLAYBOOK_CONTENT[strategyName];

            const loyaltyEl = document.getElementById('strategy-loyalty');
            const discountEl = document.getElementById('strategy-discount');
            const marketingEl = document.getElementById('strategy-marketing');

            if (loyaltyEl) loyaltyEl.textContent = content.loyalty;
            if (discountEl) discountEl.textContent = content.discount;
            if (marketingEl) marketingEl.textContent = content.marketing;
        });
    });
}

// Table Database Explorer
function setupTableExplorer(customers) {
    const tbody = document.getElementById('customer-table-body');
    const recordCounter = document.getElementById('table-record-count');
    const searchInput = document.getElementById('search-input');
    const personaFilter = document.getElementById('filter-persona');
    const genderFilter = document.getElementById('filter-gender');
    const prevBtn = document.getElementById('btn-prev');
    const nextBtn = document.getElementById('btn-next');
    const pageEl = document.getElementById('current-page');

    if (!tbody) return;

    let filteredList = [...customers];
    let currentPage = 1;
    const itemsPerPage = 12;

    function applyFilters() {
        const query = searchInput.value.trim().toLowerCase();
        const persona = personaFilter.value;
        const gender = genderFilter.value;

        filteredList = customers.filter(c => {
            const matchesQuery = query === '' || String(c.CustomerID).includes(query);
            const matchesPersona = persona === 'all' || c.Persona === persona;
            const matchesGender = gender === 'all' || c.Gender === gender;
            return matchesQuery && matchesPersona && matchesGender;
        });

        currentPage = 1;
        renderTable();
    }

    function renderTable() {
        tbody.innerHTML = '';
        
        const totalItems = filteredList.length;
        const totalPages = Math.ceil(totalItems / itemsPerPage) || 1;

        // Caps current page
        if (currentPage > totalPages) currentPage = totalPages;
        if (currentPage < 1) currentPage = 1;

        const startIndex = (currentPage - 1) * itemsPerPage;
        const endIndex = Math.min(startIndex + itemsPerPage, totalItems);
        const pagedItems = filteredList.slice(startIndex, endIndex);

        if (pagedItems.length === 0) {
            tbody.innerHTML = `<tr><td colspan="7" style="text-align: center; color: #64748b; padding: 2rem;">No matching customer records found.</td></tr>`;
        } else {
            pagedItems.forEach(c => {
                const tr = document.createElement('tr');
                
                let dotColor = getPersonaColor(c.Persona);
                let recText = getDynamicRecommendation(c.Persona);

                tr.innerHTML = `
                    <td><strong>#${c.CustomerID}</strong></td>
                    <td>${c.Gender}</td>
                    <td>${c.Age}</td>
                    <td>$${c['Annual Income (k$)']}k</td>
                    <td>
                        <div style="display: flex; align-items: center; gap: 0.5rem;">
                            <span>${c['Spending Score (1-100)']}</span>
                            <div style="width: 50px; height: 4px; background: rgba(255,255,255,0.05); border-radius: 2px; overflow: hidden;">
                                <div style="width: ${c['Spending Score (1-100)']}%; height: 100%; background: ${dotColor};"></div>
                            </div>
                        </div>
                    </td>
                    <td>
                        <span style="display: inline-flex; align-items: center; gap: 0.35rem;">
                            <span class="color-dot" style="background-color: ${dotColor}; margin-right: 0;"></span>
                            ${c.Persona}
                        </span>
                    </td>
                    <td><span class="text-secondary" style="font-size: 0.8rem; font-weight: 500;">${recText}</span></td>
                `;
                tbody.appendChild(tr);
            });
        }

        // Update count and pages
        recordCounter.textContent = `Showing ${startIndex + 1}-${endIndex} of ${totalItems} customers`;
        pageEl.textContent = `Page ${currentPage} of ${totalPages}`;

        // Update disabled buttons
        prevBtn.disabled = currentPage === 1;
        nextBtn.disabled = currentPage === totalPages;
    }

    function getDynamicRecommendation(persona) {
        if (persona === "Premium Customers") return "🏆 Direct VIP Concierge invitation";
        if (persona === "Conservative Buyers") return "📦 Deploy luxury bundle cross-sell";
        if (persona === "Young Spenders") return "⚡ Send social-app flash sale discount";
        if (persona === "Budget Customers") return "🏷️ Trigger automated clearance sale flyer";
        return "✉️ Push standard newsletter & standard promo";
    }

    // Add Listeners
    searchInput.addEventListener('input', applyFilters);
    personaFilter.addEventListener('change', applyFilters);
    genderFilter.addEventListener('change', applyFilters);

    prevBtn.addEventListener('click', () => {
        if (currentPage > 1) {
            currentPage--;
            renderTable();
        }
    });

    nextBtn.addEventListener('click', () => {
        const totalPages = Math.ceil(filteredList.length / itemsPerPage);
        if (currentPage < totalPages) {
            currentPage++;
            renderTable();
        }
    });

    // Initial render
    renderTable();
}
