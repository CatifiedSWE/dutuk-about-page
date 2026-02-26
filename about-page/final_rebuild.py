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

    # 2. EXTRACT EXISTING SECTIONS
    def extract_section(section_id, html_content):
        pattern = re.compile(rf'(<section\s+id="{section_id}"[^>]*>.*?</section>)', re.DOTALL)
        match = pattern.search(html_content)
        if match:
            return match.group(1), pattern.sub(f'<!-- {section_id} PLACEHOLDER -->', html_content)
        return None, html_content

    sections = {}
    existing_ids = [
        "hero-section",
        "how-it-works",
        "advantage-section",
        "ecosystem-section",
        "bridge-pin-container",
        "resolution-section",
        "chaos-pin-container" # Will extract to remove it
    ]

    for sid in existing_ids:
        sec_html, html = extract_section(sid, html)
        sections[sid] = sec_html

    # Remove the placeholders from the html so we have a clean body
    for sid in existing_ids:
        html = html.replace(f'<!-- {sid} PLACEHOLDER -->', '')

    # 3. BUILD GENERATED SECTIONS HTML
    
    # 3.1 WHAT IS DUTUK? (Section 2)
    what_is_dutuk_html = """
    <!-- Phase 2: What is Dutuk? -->
    <section id="what-is-dutuk" data-scroll-section class="py-24 bg-white relative overflow-hidden">
        <div class="max-w-4xl mx-auto px-6 text-center">
            <div class="inline-flex w-16 h-16 rounded-full bg-dutuk-maroon/5 items-center justify-center mb-8">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#800000" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <circle cx="12" cy="12" r="10"></circle>
                    <circle cx="12" cy="12" r="6"></circle>
                    <circle cx="12" cy="12" r="2"></circle>
                </svg>
            </div>
            <h2 class="font-display text-4xl md:text-5xl font-bold text-dutuk-charcoal mb-8 tracking-tight">
                What is Dutuk?
            </h2>
            <p class="text-lg md:text-xl text-dutuk-charcoal/65 font-normal leading-relaxed max-w-2xl mx-auto">
                Dutuk connects event vendors with customers who are actively planning events. Customers enter their budget and event details. We match them with the right vendors. You receive genuine leads and booking opportunities.
            </p>
        </div>
    </section>
    """

    # 3.2 TRUST & SAFETY (Section 7)
    trust_safety_html = """
    <!-- Phase 7: Trust & Safety -->
    <section id="trust-safety" data-scroll-section class="py-24 bg-dutuk-alabaster relative overflow-hidden border-t border-dutuk-maroon/5 border-b">
        <div class="max-w-5xl mx-auto px-6">
            <div class="text-center mb-16">
                <h2 class="font-display text-4xl md:text-5xl font-bold text-dutuk-charcoal mb-4 tracking-tight">
                    Trust & Safety
                </h2>
                <p class="text-dutuk-charcoal/65 font-normal">We keep it simple, honest, and professional</p>
            </div>
            
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 max-w-3xl mx-auto">
                <div class="bg-white p-6 rounded-2xl flex items-center gap-4 shadow-sm border border-dutuk-maroon/5 group">
                    <div class="w-10 h-10 rounded-full bg-dutuk-alabaster flex flex-shrink-0 items-center justify-center">
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#800000" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
                            <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path>
                        </svg>
                    </div>
                    <span class="text-dutuk-charcoal font-medium">Genuine event inquiries</span>
                </div>
                <div class="bg-white p-6 rounded-2xl flex items-center gap-4 shadow-sm border border-dutuk-maroon/5 group">
                    <div class="w-10 h-10 rounded-full bg-dutuk-alabaster flex flex-shrink-0 items-center justify-center">
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#800000" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
                            <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path>
                        </svg>
                    </div>
                    <span class="text-dutuk-charcoal font-medium">Transparent communication</span>
                </div>
                <div class="bg-white p-6 rounded-2xl flex items-center gap-4 shadow-sm border border-dutuk-maroon/5 group">
                    <div class="w-10 h-10 rounded-full bg-dutuk-alabaster flex flex-shrink-0 items-center justify-center">
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#800000" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
                            <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path>
                        </svg>
                    </div>
                    <span class="text-dutuk-charcoal font-medium">Customer ratings & reviews</span>
                </div>
                <div class="bg-white p-6 rounded-2xl flex items-center gap-4 shadow-sm border border-dutuk-maroon/5 group">
                    <div class="w-10 h-10 rounded-full bg-dutuk-alabaster flex flex-shrink-0 items-center justify-center">
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#800000" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
                            <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path>
                        </svg>
                    </div>
                    <span class="text-dutuk-charcoal font-medium">Professional platform support</span>
                </div>
            </div>
        </div>
    </section>
    """

    # 3.3 EARLY VENDOR BENEFITS (Section 8)
    early_vendor_html = """
    <!-- Phase 8: Early Vendor Benefits -->
    <section id="early-vendor-benefits" data-scroll-section class="py-32 bg-[url('https://images.unsplash.com/photo-1550684848-fac1c5b4e853?q=80&w=2940&auto=format&fit=crop')] bg-cover bg-center relative overflow-hidden group">
        <!-- Overlay to match image screenshot -->
        <div class="absolute inset-0 bg-[#2D2319]/95 pointer-events-none"></div>
        <!-- Light flare -->
        <div class="absolute -top-32 -right-32 w-[35rem] h-[35rem] bg-[#FFD7A0]/20 blur-[120px] rounded-full pointer-events-none"></div>
        
        <div class="max-w-4xl mx-auto px-6 md:px-12 relative z-10">
            <div class="text-center mb-16">
                <h2 class="font-display text-4xl md:text-5xl font-bold text-white mb-4 tracking-tight drop-shadow-md">
                    Early Vendor Benefits
                </h2>
            </div>
            
            <div class="flex flex-col gap-0 max-w-3xl mx-auto border-t border-white/5">
                <div class="py-8 flex items-center gap-6 border-b border-white/5 hover:bg-white/5 transition-colors duration-300 px-4 group/item cursor-default">
                    <span class="text-2xl md:text-3xl transform group-hover/item:-translate-y-1 transition-transform xl:group-hover/item:scale-110">🚀</span>
                    <span class="text-white/90 font-medium text-lg md:text-xl font-sans tracking-wide">Free registration during launch</span>
                </div>
                <div class="py-8 flex items-center gap-6 border-b border-white/5 hover:bg-white/5 transition-colors duration-300 px-4 group/item cursor-default">
                    <span class="text-2xl md:text-3xl transform group-hover/item:-translate-y-1 transition-transform xl:group-hover/item:scale-110">🚀</span>
                    <span class="text-white/90 font-medium text-lg md:text-xl font-sans tracking-wide">Priority listing for early vendors</span>
                </div>
                <div class="py-8 flex items-center gap-6 border-b border-white/5 hover:bg-white/5 transition-colors duration-300 px-4 group/item cursor-default">
                    <span class="text-2xl md:text-3xl transform group-hover/item:-translate-y-1 transition-transform xl:group-hover/item:scale-110">🚀</span>
                    <span class="text-white/90 font-medium text-lg md:text-xl font-sans tracking-wide">No fee initially</span>
                </div>
            </div>
            
            <div class="mt-20 text-center">
                <p class="text-white/50 font-medium font-sans italic tracking-wide">Limited early vendor slots available.</p>
            </div>
        </div>
    </section>
    """

    # 4. REASSEMBLE IN EXACT REQUIRED ORDER
    ordered_body = f"""
    {sections.get('hero-section', '')}
    {what_is_dutuk_html}
    {sections.get('how-it-works', '')}
    {sections.get('advantage-section', '')}
    {sections.get('ecosystem-section', '')}
    {sections.get('bridge-pin-container', '')}
    {trust_safety_html}
    {early_vendor_html}
    {sections.get('resolution-section', '')}
    """

    # Insert back into the body
    parts = html.split('<div class="noise"></div>')
    if len(parts) >= 2:
        html = parts[0] + '<div class="noise"></div>\n' + ordered_body + parts[1]
    else:
        # fallback if parts split fails, insert after body open
        body_open_pattern = re.compile(r'(<body[^>]*>)', re.IGNORECASE)
        html = body_open_pattern.sub(r'\1\n<div class="noise"></div>\n' + ordered_body, html, count=1)

    # 5. REMOVE NAVBAR && CHAOS JS REFERENCES
    html = re.sub(r'/\*\s*─── Navbar frosted glass on scroll ───\s*\*/.*?updateNavbar\(\);', '', html, flags=re.DOTALL)
    html = html.replace('gsap.to("#navbar", { autoAlpha: 1, y: 0, duration: 0.4 })', 'null')
    
    # Remove older floating button JS if exists
    html = re.sub(r'// ─── Navbar frosted glass on scroll ───.*?updateNavbar\(\);', '', html, flags=re.DOTALL)

    # Remove Chaos ScrollTrigger
    html = re.sub(r'// 3\. CHAOS — pin only.*?(?=// 4\. BRIDGE)', '', html, flags=re.DOTALL)

    # Update Global Alive Reveals pinning IDs (removing chaos-pin-container and advantage-section because we want advantage to animate organically)
    # The current code might have different Sets, we will forcefully ensure the right animations
    
    # Remove GSAP array initialization for missing chaos elements to prevent errors
    html = html.replace('const chaosTl = gsap', '// removed chaosTl')
    html = re.sub(r'\.timeline\(\{\s*paused:\s*true\s*\}\).*?\n\s*\.to\(\s*"#chaos-desc".*?;\s*', '', html, flags=re.DOTALL)
    html = html.replace('function completeChaosTl() {', 'function completeChaosTl() { return; /* removed */')
    html = re.sub(r'function completeChaosTl\(\)\s*\{.*?\}', 'function completeChaosTl() {}', html, flags=re.DOTALL)

    # Add the NEW sections to Global Alive Reveals
    # Find the set initialization:
    html = re.sub(
        r'const pinnedIds = new Set\(\[[^\]]+\]\);',
        'const pinnedIds = new Set(["bridge-pin-container", "how-it-works"]);',
        html
    )

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(html)
    print("HTML restructuring completed successfully.")
except Exception as e:
    print("Error during script execution:")
    traceback.print_exc()
