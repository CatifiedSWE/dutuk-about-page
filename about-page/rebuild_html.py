import re
import traceback

file_path = r"e:\My Programming Projects\dutuk-about-page\about-page\index.html"
try:
    with open(file_path, "r", encoding="utf-8") as f:
        html = f.read()

    # 1. REMOVE NAVBAR
    nav_pattern = re.compile(r'<nav id="navbar".*?</nav>', re.DOTALL)
    html = nav_pattern.sub('', html)
    
    # Remove CSS related to navbar
    css_pattern = re.compile(r'/\*\s*─── Floating Pill Navbar ───\s*\*/.*?/\*\s*CTA pill inside navbar\s*\*/.*?}\s*}\s*/\*', re.DOTALL)
    html = css_pattern.sub('/*', html)
    
    # Remove "The Chaos" entirely
    chaos_pattern = re.compile(r'<section id="chaos-pin-container".*?</section>', re.DOTALL)
    html = chaos_pattern.sub('', html)

    # 2. EXTRACT ALL SECTIONS
    def extract_section(section_id, html_content):
        # Finds <section id="XYZ" ...> ... </section>
        pattern = re.compile(rf'(<section\s+id="{section_id}"[^>]*>.*?</section>)', re.DOTALL)
        match = pattern.search(html_content)
        if match:
            return match.group(1), pattern.sub(f'<!-- {section_id} PLACEHOLDER -->', html_content)
        return None, html_content

    sections = {}
    section_ids = [
        "hero-section",
        "what-is-dutuk",
        "how-it-works",
        "advantage-section",
        "ecosystem-section",
        "bridge-pin-container",
        "trust-safety",
        "resolution-section"
    ]

    for sid in section_ids:
        sec_html, html = extract_section(sid, html)
        sections[sid] = sec_html

    # Remove the placeholders from the html so we have a clean body to insert into
    for sid in section_ids:
        html = html.replace(f'<!-- {sid} PLACEHOLDER -->', '')

    # 3. BUILD EARLY VENDOR BENEFITS HTML
    early_vendor_html = """
    <!-- Phase X: Early Vendor Benefits -->
    <section id="early-vendor-benefits" data-scroll-section class="py-24 bg-dutuk-maroon relative overflow-hidden">
        <div class="absolute inset-0 bg-black/10 pointer-events-none"></div>
        <!-- subtle light blur at top to mimic the warm glow from the screenshot -->
        <div class="absolute top-0 right-1/4 w-96 h-96 bg-yellow-500/10 blur-[100px] rounded-full pointer-events-none"></div>
        
        <div class="max-w-4xl mx-auto px-6 md:px-12 relative z-10">
            <div class="text-center mb-16">
                <h2 class="font-display text-4xl md:text-5xl font-bold text-white mb-4 tracking-tight">
                    Early Vendor Benefits
                </h2>
            </div>
            
            <div class="flex flex-col gap-0 max-w-3xl mx-auto border-t border-b border-white/10">
                <div class="py-8 flex items-center gap-6 border-b border-white/10 hover:bg-white/5 transition-colors duration-300 px-4 group">
                    <span class="text-2xl md:text-3xl transform group-hover:-translate-y-1 transition-transform">🚀</span>
                    <span class="text-white font-medium text-lg md:text-xl relative top-1">Free registration during launch</span>
                </div>
                <div class="py-8 flex items-center gap-6 border-b border-white/10 hover:bg-white/5 transition-colors duration-300 px-4 group">
                    <span class="text-2xl md:text-3xl transform group-hover:-translate-y-1 transition-transform">🚀</span>
                    <span class="text-white font-medium text-lg md:text-xl relative top-1">Priority listing for early vendors</span>
                </div>
                <div class="py-8 flex items-center gap-6 hover:bg-white/5 transition-colors duration-300 px-4 group">
                    <span class="text-2xl md:text-3xl transform group-hover:-translate-y-1 transition-transform">🚀</span>
                    <span class="text-white font-medium text-lg md:text-xl relative top-1">No fee initially</span>
                </div>
            </div>
            
            <div class="mt-16 text-center">
                <p class="text-white/60 font-medium italic">Limited early vendor slots available.</p>
            </div>
        </div>
    </section>
"""

    # 4. REASSEMBLE IN EXACT REQUIRED ORDER
    ordered_body = f"""
    {sections.get('hero-section', '')}
    {sections.get('what-is-dutuk', '')}
    {sections.get('how-it-works', '')}
    {sections.get('advantage-section', '')}
    {sections.get('ecosystem-section', '')}
    {sections.get('bridge-pin-container', '')}
    {sections.get('trust-safety', '')}
    {early_vendor_html}
    {sections.get('resolution-section', '')}
    """

    # Insert back into the body
    parts = html.split('<div class="noise"></div>')
    if len(parts) >= 2:
        html = parts[0] + '<div class="noise"></div>\n' + ordered_body + parts[1]
    else:
        print("Warning: noise div not found, appending before script.")
        # fallback if parts split fails
        html = html.replace('<script>', ordered_body + '\n<script>', 1)

    # 5. REMOVE NAVBAR && CHAOS JS REFERENCES
    html = re.sub(r'/\*\s*─── Navbar frosted glass on scroll ───\s*\*/.*?updateNavbar\(\);', '', html, flags=re.DOTALL)
    html = html.replace('gsap.to("#navbar", { autoAlpha: 1, y: 0, duration: 0.4 })', 'null')

    # Since Chaos is deleted from DOM, we should remove its ScrollTrigger initialization so it doesn't crash GSAP
    html = re.sub(r'// 3\. CHAOS — pin only.*?}\);', '', html, flags=re.DOTALL)
    html = re.sub(r'ScrollTrigger\.create\(\{\s*trigger:\s*"#chaos-pin-container".*?\}\);', '', html, flags=re.DOTALL)

    # Update pinnedIds in "6. Global Alive Reveals" 
    html = html.replace('"chaos-pin-container",', '')
    
    # Add early vendor benefits to Global Alive Reveals
    html = html.replace('"advantage-section",', '"advantage-section",\n        "early-vendor-benefits",')

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(html)
    print("HTML restructuring completed successfully.")
except Exception as e:
    print("Error during script execution:")
    traceback.print_exc()
