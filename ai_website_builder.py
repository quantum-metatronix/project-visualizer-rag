#!/usr/bin/env python3
"""
AI-Powered Website Builder
A tool that generates websites using AI and WASM microservices
"""

import os
import json
import subprocess
from pathlib import Path
from typing import Dict, List, Optional
import openai

class AIWebsiteBuilder:
    def __init__(self, output_dir: str = "generated_websites"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.openai_client = openai.OpenAI()
        
    def generate_website_structure(self, description: str, features: List[str]) -> Dict:
        """Generate website structure using AI"""
        prompt = f"""
        Create a website structure for: {description}
        
        Required features: {', '.join(features)}
        
        Return a JSON structure with:
        - pages: list of page objects with name, route, and content description
        - components: list of reusable components needed
        - styling: CSS framework and color scheme
        - functionality: JavaScript features needed
        
        Make it modern, responsive, and user-friendly.
        """
        
        try:
            response = self.openai_client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are an expert web developer and designer."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7
            )
            
            content = response.choices[0].message.content
            # Extract JSON from the response
            start = content.find('{')
            end = content.rfind('}') + 1
            json_content = content[start:end]
            
            return json.loads(json_content)
        except Exception as e:
            print(f"Error generating structure: {e}")
            return self._get_default_structure()
    
    def _get_default_structure(self) -> Dict:
        """Fallback website structure"""
        return {
            "pages": [
                {"name": "Home", "route": "/", "content": "Landing page with hero section"},
                {"name": "About", "route": "/about", "content": "About page with company info"},
                {"name": "Contact", "route": "/contact", "content": "Contact form and information"}
            ],
            "components": ["Header", "Footer", "Navigation", "Hero", "ContactForm"],
            "styling": {"framework": "Tailwind CSS", "theme": "modern-blue"},
            "functionality": ["responsive-design", "form-validation", "smooth-scrolling"]
        }
    
    def generate_html_page(self, page_info: Dict, structure: Dict) -> str:
        """Generate HTML for a specific page"""
        prompt = f"""
        Generate a complete HTML page for: {page_info['name']}
        
        Page description: {page_info['content']}
        Styling framework: {structure['styling']['framework']}
        Theme: {structure['styling']['theme']}
        
        Include:
        - Semantic HTML5 structure
        - Responsive design with Tailwind CSS
        - Modern, clean design
        - Accessibility features
        - SEO-friendly meta tags
        
        Make it production-ready and visually appealing.
        """
        
        try:
            response = self.openai_client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are an expert frontend developer specializing in modern HTML/CSS."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.5
            )
            
            return response.choices[0].message.content
        except Exception as e:
            print(f"Error generating HTML: {e}")
            return self._get_default_html(page_info['name'])
    
    def _get_default_html(self, page_name: str) -> str:
        """Fallback HTML template"""
        return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{page_name}</title>
    <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-gray-50">
    <header class="bg-white shadow-sm">
        <nav class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex justify-between h-16">
                <div class="flex items-center">
                    <h1 class="text-xl font-bold text-gray-900">Website</h1>
                </div>
                <div class="flex items-center space-x-4">
                    <a href="/" class="text-gray-700 hover:text-gray-900">Home</a>
                    <a href="/about" class="text-gray-700 hover:text-gray-900">About</a>
                    <a href="/contact" class="text-gray-700 hover:text-gray-900">Contact</a>
                </div>
            </div>
        </nav>
    </header>
    
    <main class="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
        <div class="px-4 py-6 sm:px-0">
            <h1 class="text-3xl font-bold text-gray-900 mb-6">{page_name}</h1>
            <p class="text-gray-600">Welcome to the {page_name.lower()} page.</p>
        </div>
    </main>
    
    <footer class="bg-gray-800 text-white py-8 mt-12">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <p class="text-center">&copy; 2024 Website. All rights reserved.</p>
        </div>
    </footer>
</body>
</html>"""
    
    def generate_css(self, structure: Dict) -> str:
        """Generate custom CSS styles"""
        theme = structure['styling']['theme']
        
        css_content = f"""
/* Custom styles for {theme} theme */
:root {{
    --primary-color: #3b82f6;
    --secondary-color: #1e40af;
    --accent-color: #f59e0b;
    --text-color: #1f2937;
    --bg-color: #f9fafb;
}}

.hero-section {{
    background: linear-gradient(135deg, var(--primary-color), var(--secondary-color));
    color: white;
    padding: 4rem 0;
}}

.card {{
    background: white;
    border-radius: 0.5rem;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
    padding: 1.5rem;
    margin-bottom: 1rem;
}}

.btn-primary {{
    background-color: var(--primary-color);
    color: white;
    padding: 0.75rem 1.5rem;
    border-radius: 0.375rem;
    text-decoration: none;
    display: inline-block;
    transition: background-color 0.2s;
}}

.btn-primary:hover {{
    background-color: var(--secondary-color);
}}

@media (max-width: 768px) {{
    .hero-section {{
        padding: 2rem 0;
    }}
    
    .card {{
        margin: 0.5rem;
    }}
}}
"""
        return css_content
    
    def generate_javascript(self, structure: Dict) -> str:
        """Generate JavaScript functionality"""
        js_content = """
// Website functionality
document.addEventListener('DOMContentLoaded', function() {
    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
    
    // Form validation
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const inputs = form.querySelectorAll('input[required], textarea[required]');
            let isValid = true;
            
            inputs.forEach(input => {
                if (!input.value.trim()) {
                    isValid = false;
                    input.classList.add('border-red-500');
                } else {
                    input.classList.remove('border-red-500');
                }
            });
            
            if (!isValid) {
                e.preventDefault();
                alert('Please fill in all required fields.');
            }
        });
    });
    
    // Mobile menu toggle
    const mobileMenuButton = document.querySelector('[data-mobile-menu-button]');
    const mobileMenu = document.querySelector('[data-mobile-menu]');
    
    if (mobileMenuButton && mobileMenu) {
        mobileMenuButton.addEventListener('click', function() {
            mobileMenu.classList.toggle('hidden');
        });
    }
    
    // Intersection Observer for animations
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('animate-fade-in');
            }
        });
    }, observerOptions);
    
    // Observe elements with animation class
    document.querySelectorAll('.animate-on-scroll').forEach(el => {
        observer.observe(el);
    });
});

// Utility functions
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `fixed top-4 right-4 p-4 rounded-md shadow-lg z-50 ${
        type === 'success' ? 'bg-green-500' : 
        type === 'error' ? 'bg-red-500' : 'bg-blue-500'
    } text-white`;
    notification.textContent = message;
    
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.remove();
    }, 3000);
}

// WASM integration placeholder
async function loadWasmModule(modulePath) {
    try {
        const wasmModule = await WebAssembly.instantiateStreaming(fetch(modulePath));
        return wasmModule.instance.exports;
    } catch (error) {
        console.error('Failed to load WASM module:', error);
        return null;
    }
}
"""
        return js_content
    
    def create_website(self, name: str, description: str, features: List[str]) -> str:
        """Create a complete website"""
        print(f"Creating website: {name}")
        
        # Create project directory
        project_dir = self.output_dir / name
        project_dir.mkdir(exist_ok=True)
        
        # Generate website structure
        print("Generating website structure...")
        structure = self.generate_website_structure(description, features)
        
        # Create directories
        (project_dir / "css").mkdir(exist_ok=True)
        (project_dir / "js").mkdir(exist_ok=True)
        (project_dir / "assets").mkdir(exist_ok=True)
        
        # Generate and save CSS
        print("Generating CSS...")
        css_content = self.generate_css(structure)
        with open(project_dir / "css" / "styles.css", "w") as f:
            f.write(css_content)
        
        # Generate and save JavaScript
        print("Generating JavaScript...")
        js_content = self.generate_javascript(structure)
        with open(project_dir / "js" / "main.js", "w") as f:
            f.write(js_content)
        
        # Generate HTML pages
        print("Generating HTML pages...")
        for page in structure.get('pages', []):
            print(f"  Creating {page['name']} page...")
            html_content = self.generate_html_page(page, structure)
            
            # Save HTML file
            filename = "index.html" if page['route'] == "/" else f"{page['name'].lower()}.html"
            with open(project_dir / filename, "w") as f:
                f.write(html_content)
        
        # Create package.json for potential WASM integration
        package_json = {
            "name": name.lower().replace(" ", "-"),
            "version": "1.0.0",
            "description": description,
            "main": "index.html",
            "scripts": {
                "serve": "python -m http.server 8000",
                "build": "echo 'Build process not configured'"
            },
            "dependencies": {},
            "devDependencies": {}
        }
        
        with open(project_dir / "package.json", "w") as f:
            json.dump(package_json, f, indent=2)
        
        # Create README
        readme_content = f"""# {name}

{description}

## Features
{chr(10).join(f'- {feature}' for feature in features)}

## Getting Started

1. Open `index.html` in a web browser
2. Or serve with Python: `python -m http.server 8000`
3. Navigate to `http://localhost:8000`

## Structure
- `index.html` - Main landing page
- `css/styles.css` - Custom styles
- `js/main.js` - JavaScript functionality
- `assets/` - Images and other assets

## WASM Integration
This website is prepared for WASM microservices integration.
Add your WASM modules to the `assets/` directory and use the `loadWasmModule()` function.

Generated by AI Website Builder
"""
        
        with open(project_dir / "README.md", "w") as f:
            f.write(readme_content)
        
        print(f"Website '{name}' created successfully in {project_dir}")
        return str(project_dir)

def main():
    """CLI interface for the AI Website Builder"""
    import argparse
    
    parser = argparse.ArgumentParser(description="AI-Powered Website Builder")
    parser.add_argument("name", help="Website name")
    parser.add_argument("description", help="Website description")
    parser.add_argument("--features", nargs="+", default=["responsive-design", "contact-form"], 
                       help="Website features")
    parser.add_argument("--output", default="generated_websites", help="Output directory")
    
    args = parser.parse_args()
    
    builder = AIWebsiteBuilder(args.output)
    project_path = builder.create_website(args.name, args.description, args.features)
    
    print(f"\n✅ Website created at: {project_path}")
    print(f"🌐 Open {project_path}/index.html in your browser to view")

if __name__ == "__main__":
    main()

