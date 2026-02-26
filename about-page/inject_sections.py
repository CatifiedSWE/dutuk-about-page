import re
import os

file_path = r"e:\My Programming Projects\dutuk-about-page\about-page\index.html"
with open(file_path, "r", encoding="utf-8") as f:
    html = f.read()

# 1. ADD "WHAT IS DUTUK?" SECTION
what_is_dutuk_html = """
    <!-- Phase X: What is Dutuk? -->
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

# Insert right after Hero section
html = html.replace('<!-- Phase 2: The User\'s Chaos (Pinned Snap Scroll) -->', what_is_dutuk_html + '\n    <!-- Phase 2: The User\'s Chaos (Pinned Snap Scroll) -->')

# 2. ADD "TRUST & SAFETY" SECTION
trust_safety_html = """
    <!-- Phase Y: Trust & Safety -->
    <section id="trust-safety" data-scroll-section class="py-24 bg-dutuk-alabaster relative overflow-hidden border-t border-dutuk-maroon/5 border-b">
        <div class="max-w-5xl mx-auto px-6">
            <div class="text-center mb-16">
                <h2 class="font-display text-4xl md:text-5xl font-bold text-dutuk-charcoal mb-4 tracking-tight">
                    Trust & Safety
                </h2>
                <p class="text-dutuk-charcoal/65 font-normal">We keep it simple, honest, and professional</p>
            </div>
            
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 max-w-3xl mx-auto">
                <div class="bg-white p-6 rounded-2xl flex items-center gap-4 shadow-sm border border-dutuk-maroon/5">
                    <div class="w-10 h-10 rounded-full bg-dutuk-alabaster flex flex-shrink-0 items-center justify-center">
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#800000" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
                            <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path>
                        </svg>
                    </div>
                    <span class="text-dutuk-charcoal font-medium">Genuine event inquiries</span>
                </div>
                <div class="bg-white p-6 rounded-2xl flex items-center gap-4 shadow-sm border border-dutuk-maroon/5">
                    <div class="w-10 h-10 rounded-full bg-dutuk-alabaster flex flex-shrink-0 items-center justify-center">
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#800000" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
                            <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path>
                        </svg>
                    </div>
                    <span class="text-dutuk-charcoal font-medium">Transparent communication</span>
                </div>
                <div class="bg-white p-6 rounded-2xl flex items-center gap-4 shadow-sm border border-dutuk-maroon/5">
                    <div class="w-10 h-10 rounded-full bg-dutuk-alabaster flex flex-shrink-0 items-center justify-center">
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#800000" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
                            <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path>
                        </svg>
                    </div>
                    <span class="text-dutuk-charcoal font-medium">Customer ratings & reviews</span>
                </div>
                <div class="bg-white p-6 rounded-2xl flex items-center gap-4 shadow-sm border border-dutuk-maroon/5">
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

# Insert between Earn More Bookings (Bridge) and How It Works.
# Search for end of Bridge section:
html = html.replace('<!-- Phase 4: How It Works (4-Step Vendor Timeline) -->', trust_safety_html + '\n    <!-- Phase 4: How It Works (4-Step Vendor Timeline) -->')


# 3. SWAP ECOSYSTEM and ADVANTAGE sections.
ecosystem_match = re.search(r'(<!-- Phase 5: Who Can Join \(The Ecosystem\) -->.*?)</section>', html, re.DOTALL)
advantage_match = re.search(r'(<!-- Phase 6: Why Join \(The Advantage\) -->.*?)</section>', html, re.DOTALL)

if ecosystem_match and advantage_match:
    eco_html = ecosystem_match.group(0)
    adv_html = advantage_match.group(0)
    
    # We remove both from the html
    html = html.replace(eco_html, "%%%ECOSYSTEM_PLACEHOLDER%%%")
    html = html.replace(adv_html, "%%%ADVANTAGE_PLACEHOLDER%%%")
    
    # And replace them in the opposite placeholder spots
    html = html.replace("%%%ECOSYSTEM_PLACEHOLDER%%%", adv_html)
    html = html.replace("%%%ADVANTAGE_PLACEHOLDER%%%", eco_html)
    
    print("Successfully swapped sections.")
else:
    print("Could not find sections to swap.")

with open(file_path, "w", encoding="utf-8") as f:
    f.write(html)
print("Finished!")
