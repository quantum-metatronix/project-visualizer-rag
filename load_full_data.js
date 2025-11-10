// Complete project data extracted from copilot activity history
const COMPLETE_PROJECTS_DATA = [
    {
        "name": "termux_cxx_operations_project",
        "topic": "Termux/CXX Operations",
        "conversations": [
            "Copying Files and SSH Access via Termux and CXX",
            "Installing DuckDB-WASM on Android via Termux"
        ],
        "recommendations": "Automate file copy and SSH tasks with shell scripts. Explore using DuckDB-WASM for in-app analytics on Android.",
        "codeGenerated": true,
        "technologies": ["Shell", "SSH", "DuckDB-WASM", "Android"]
    },
    {
        "name": "other_project",
        "topic": "Other",
        "conversations": [
            "Hosting Google Sites and Cloud Reseller Insights",
            "Installing DuckDB on Android Options",
            "Understanding Agendas and Strategic Clarity",
            "Kotlin IDE and Clipboard Auto-Paste Concept Conversion to C++",
            "Comparison of Design Systems",
            "Addressing Online Gambling Accountability and African Regulation Ideas",
            "Legal Implications of Knowingly Transmitting Diseases",
            "Addressing Political Misrepresentation and Identity Concerns",
            "Societal Challenges and Gentrification Discussion",
            "Security Framework and Website Creation Ideas",
            "Horse Pedigree and Racing Index Tool Design"
        ],
        "recommendations": "This is a catch-all for miscellaneous topics. Review for any potential new projects or ideas.",
        "codeGenerated": false,
        "technologies": ["Various"]
    },
    {
        "name": "cloud_infrastructure_gcp_project",
        "topic": "Cloud Infrastructure/GCP",
        "conversations": [
            "Python File Consolidation and Agent Coordination Using GCloud VM",
            "Integrating Termius with Gcloud and Snippet Hosting Setup"
        ],
        "recommendations": "Use GCloud VM for centralized file management and agent coordination. Integrate Termius for efficient SSH and snippet management.",
        "codeGenerated": true,
        "technologies": ["Flask", "GCP", "Python", "SSH", "VM Management"]
    },
    {
        "name": "ai_agentic_systems_project",
        "topic": "AI/Agentic Systems",
        "conversations": [
            "GenAI Template for Business Automation",
            "Preparing Files for AI-Powered Code and Log Organization",
            "Complaint About Gold Weight Fraud at Franchise",
            "Free Cloud Service Offers and Azure Details",
            "Coordinating Modular AI Projects and Agentic Models",
            "Plan for Agentic Studio App Development",
            "AI Aggregation Platform Plan & Workflow",
            "C-Based Modular AI System for Android",
            "Building a Modular AI-Native OS System",
            "Blueprint for AI System Prompt Optimization",
            "Automated Tabgold Scraping System and Horse Racing Project Details",
            "Comparison of GitHub Copilot and AI Assistant"
        ],
        "recommendations": "Develop a modular AI-native OS. Create an AI aggregation platform. Build a C-based modular AI system for Android. Optimize AI system prompts.",
        "codeGenerated": true,
        "technologies": ["React", "AI/ML", "Agent Systems", "Dashboard", "Tailwind CSS"]
    },
    {
        "name": "business_automation_strategy_project",
        "topic": "Business Automation/Strategy",
        "conversations": [
            "Modular Insurance Ecosystem Strategy and CI/CD Workflow Planning"
        ],
        "recommendations": "Design and implement a modular insurance ecosystem. Plan and automate the CI/CD workflow.",
        "codeGenerated": false,
        "technologies": ["Strategy", "CI/CD", "Insurance"]
    },
    {
        "name": "web_development_project",
        "topic": "Web Development",
        "conversations": [
            "Vision for AI-Powered Website Builder"
        ],
        "recommendations": "Create an AI-powered website builder that leverages WASM microservices and a flexible backend.",
        "codeGenerated": true,
        "technologies": ["Python", "OpenAI API", "WASM", "Website Builder", "CLI"]
    },
    {
        "name": "application_development_project",
        "topic": "Application Development",
        "conversations": [
            "Python IDEs for Android",
            "C++ GUI App for Horse Form Reader"
        ],
        "recommendations": "Develop a C++ GUI application for horse form reading. Explore Python IDE options for Android development.",
        "codeGenerated": true,
        "technologies": ["C++", "GUI", "Horse Racing", "Analytics", "Makefile"]
    },
    {
        "name": "financial_analysis_project",
        "topic": "Financial Analysis",
        "conversations": [
            "Credit Score and Mortgage Strategy"
        ],
        "recommendations": "Build a tool to analyze credit scores and devise mortgage strategies.",
        "codeGenerated": false,
        "technologies": ["Finance", "Credit Analysis", "Mortgage"]
    },
    {
        "name": "fraud_detection_ethics_project",
        "topic": "Fraud Detection/Ethics",
        "conversations": [
            "Fixing a Rigged Jeweler's Scale"
        ],
        "recommendations": "Develop a system to detect and prevent fraud in weighing systems.",
        "codeGenerated": false,
        "technologies": ["Fraud Detection", "Ethics", "Weighing Systems"]
    },
    {
        "name": "psychology_ethics_project",
        "topic": "Psychology/Ethics",
        "conversations": [
            "Psychological Terms for Manipulation and Conditioning Scenarios"
        ],
        "recommendations": "Create a knowledge base or tool to identify and understand psychological manipulation and conditioning techniques.",
        "codeGenerated": false,
        "technologies": ["Psychology", "Ethics", "Knowledge Base"]
    },
    {
        "name": "social_regulatory_issues_project",
        "topic": "Social/Regulatory Issues",
        "conversations": [
            "Strategic Website Structure for Gambling Reform Platform",
            "Consulting for South African Gambling Industry Reform"
        ],
        "recommendations": "Develop a platform for gambling reform advocacy. Provide consulting services for the South African gambling industry.",
        "codeGenerated": false,
        "technologies": ["Regulatory", "Gambling Reform", "South Africa"]
    },
    {
        "name": "cybersecurity_project",
        "topic": "Cybersecurity",
        "conversations": [
            "Cybersecurity Company Branding and Strategy"
        ],
        "recommendations": "Develop a strong brand and strategy for a cybersecurity company.",
        "codeGenerated": false,
        "technologies": ["Cybersecurity", "Branding", "Strategy"]
    },
    {
        "name": "miscellaneous_general_knowledge_project",
        "topic": "Miscellaneous/General Knowledge",
        "conversations": [
            "Rothschild Family in London",
            "Discussion on Israel's Security Concerns",
            "Coca Plants and African Coca-Tree in South Africa",
            "The Tragic Tale of Nolen Musketeer"
        ],
        "recommendations": "This is a catch-all for miscellaneous topics. Review for any potential new projects or ideas.",
        "codeGenerated": false,
        "technologies": ["General Knowledge", "Research"]
    },
    {
        "name": "mobile_applications_project",
        "topic": "Mobile Applications",
        "conversations": [
            "Technology and Safety of Walkie-Talkie Apps for Android",
            "Adjusting Voice Playback Settings"
        ],
        "recommendations": "Develop a secure walkie-talkie application for Android. Create a tool for adjusting voice playback settings.",
        "codeGenerated": false,
        "technologies": ["Android", "Mobile Apps", "Walkie-Talkie", "Voice"]
    },
    {
        "name": "data_management_project",
        "topic": "Data Management",
        "conversations": [
            "Automating Database Workflow with Modern Tools",
            "Database Milestone for RDDI Project",
            "Efficient Data Integration and R Modeling Instructions"
        ],
        "recommendations": "Automate database workflows using modern tools. Achieve database milestones for the RDDI project. Implement efficient data integration and R modeling.",
        "codeGenerated": false,
        "technologies": ["Database", "R", "Data Integration", "Automation"]
    },
    {
        "name": "networking_project",
        "topic": "Networking",
        "conversations": [
            "Using Netstat for Network Statistics"
        ],
        "recommendations": "Develop a tool to monitor and analyze network statistics using netstat.",
        "codeGenerated": false,
        "technologies": ["Networking", "Netstat", "Monitoring"]
    },
    {
        "name": "finance_collectibles_project",
        "topic": "Finance/Collectibles",
        "conversations": [
            "Hidden Value in Coins"
        ],
        "recommendations": "Create a tool to identify and value hidden features in coins.",
        "codeGenerated": false,
        "technologies": ["Finance", "Collectibles", "Coin Valuation"]
    },
    {
        "name": "wasm_microservices_project",
        "topic": "WASM Microservices",
        "conversations": [
            "Spina Zonke Gaming Tips"
        ],
        "recommendations": "Develop a WASM-based microservice for providing gaming tips.",
        "codeGenerated": false,
        "technologies": ["WASM", "Microservices", "Gaming", "Spin"]
    },
    {
        "name": "blockchain_web3_project",
        "topic": "Blockchain/Web3",
        "conversations": [
            "Smart Contract Definition and Examples"
        ],
        "recommendations": "Create a resource to explain and provide examples of smart contracts.",
        "codeGenerated": true,
        "technologies": ["Solidity", "Smart Contracts", "Web3", "Blockchain", "ERC20", "NFT"]
    },
    {
        "name": "horse_racing_analytics_project",
        "topic": "Horse Racing Analytics",
        "conversations": [
            "Horse Racing Betting Template Creation",
            "Horse Racing Database Schema Design",
            "Integrating Tabgold API and Scraping Tools for Betting System",
            "Comprehensive Horse Racing Selection System"
        ],
        "recommendations": "Build a comprehensive horse racing selection system. Create a betting template. Design a database schema. Integrate Tabgold API and scraping tools.",
        "codeGenerated": true,
        "technologies": ["Flask", "SQLAlchemy", "Python", "Analytics", "Tabgold API", "Monte Carlo", "Machine Learning"]
    },
    {
        "name": "gemology_project",
        "topic": "Gemology",
        "conversations": [
            "Apps for Diamond Identification"
        ],
        "recommendations": "Develop an application for diamond identification.",
        "codeGenerated": false,
        "technologies": ["Gemology", "Diamond Identification", "Mobile Apps"]
    }
];

// Topic extraction logic derived from copilot activity history
const TOPIC_EXTRACTION_LOGIC = {
    keywords: {
        "AI/Agentic Systems": ["ai", "agentic", "agent", "genai", "automation", "modular ai", "prompt optimization", "copilot"],
        "Horse Racing Analytics": ["horse racing", "betting", "tabgold", "racing", "selection system", "pedigree"],
        "Cloud Infrastructure/GCP": ["gcp", "gcloud", "cloud", "vm", "infrastructure", "termius"],
        "Termux/CXX Operations": ["termux", "cxx", "ssh", "file copy", "android", "duckdb"],
        "Web Development": ["website", "web", "builder", "wasm", "microservices"],
        "Application Development": ["app", "gui", "c++", "python ide", "android"],
        "Blockchain/Web3": ["blockchain", "smart contract", "web3", "solidity"],
        "Data Management": ["database", "data integration", "r modeling", "workflow"],
        "Mobile Applications": ["mobile", "android", "walkie-talkie", "voice"],
        "Cybersecurity": ["cybersecurity", "security", "branding"],
        "Financial Analysis": ["credit score", "mortgage", "finance"],
        "Networking": ["netstat", "network", "statistics"],
        "Gemology": ["diamond", "gemology", "identification"]
    },
    
    extractTopic: function(conversationTitle) {
        const title = conversationTitle.toLowerCase();
        
        for (const [topic, keywords] of Object.entries(this.keywords)) {
            if (keywords.some(keyword => title.includes(keyword))) {
                return topic;
            }
        }
        
        return "Other";
    },
    
    getTopicColor: function(topic) {
        const colorMap = {
            "AI/Agentic Systems": "#0f62fe",
            "Horse Racing Analytics": "#42be65",
            "Cloud Infrastructure/GCP": "#4589ff",
            "Termux/CXX Operations": "#6f6f6f",
            "Web Development": "#24a148",
            "Application Development": "#da1e28",
            "Blockchain/Web3": "#8a3ffc",
            "Data Management": "#f1c21b",
            "Mobile Applications": "#ff832b",
            "Cybersecurity": "#ff6b6b",
            "Financial Analysis": "#42be65",
            "Networking": "#4ecdc4",
            "Gemology": "#ffd93d",
            "Other": "#6f6f6f"
        };
        
        return colorMap[topic] || "#6f6f6f";
    }
};

// Statistics about the extraction process
const EXTRACTION_STATS = {
    totalConversations: 56,
    uniqueTopics: 21,
    projectsWithCode: 7,
    extractionMethod: "Keyword-based topic classification with manual review",
    sourceFile: "copilot-activity-history.csv",
    extractionDate: new Date().toISOString().split('T')[0]
};

// Export for use in the main application
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        COMPLETE_PROJECTS_DATA,
        TOPIC_EXTRACTION_LOGIC,
        EXTRACTION_STATS
    };
}

