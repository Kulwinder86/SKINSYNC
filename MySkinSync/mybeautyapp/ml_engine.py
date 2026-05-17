

import numpy as np


# ─────────────────────────────────────────────────────────────────────────────
#  COLOR CONVERSION:  Hex → Lab  (single consolidated function)
# ─────────────────────────────────────────────────────────────────────────────

def hex_to_lab(hex_code):
    # Step 1: Parse hex → sRGB
    h    = hex_code.lstrip('#')
    srgb = np.array([int(h[i:i+2], 16) / 255.0 for i in (0, 2, 4)], dtype=float)

    # Step 2: Remove gamma → Linear RGB
    linear = np.where(
        srgb <= 0.04045,
        srgb / 12.92,
        ((srgb + 0.055) / 1.055) ** 2.4
    )

    # Step 3: Linear RGB → XYZ (D65)
    M = np.array([
        [0.4124564, 0.3575761, 0.1804375],
        [0.2126729, 0.7151522, 0.0721750],
        [0.0193339, 0.1191920, 0.9503041],
    ])
    xyz = M @ linear

    # Step 4: XYZ → Lab
    xyz_n = xyz / np.array([0.95047, 1.00000, 1.08883])  # D65 white point
    f = np.where(
        xyz_n > 0.008856,
        np.cbrt(xyz_n),
        (903.3 * xyz_n + 16.0) / 116.0
    )
    return np.array([116.0*f[1] - 16.0, 500.0*(f[0] - f[1]), 200.0*(f[1] - f[2])])


# ─────────────────────────────────────────────────────────────────────────────
#  DELTA E76 DISTANCE & SCORE CONVERSION
# ─────────────────────────────────────────────────────────────────────────────

def delta_e_76(lab1, lab2):
    return float(np.linalg.norm(lab1 - lab2))


def delta_e_to_score(delta_e, ceiling=60.0):
    score = (1.0 - delta_e / ceiling) * 100.0
    return round(max(0.0, min(100.0, score)), 2)


# ─────────────────────────────────────────────────────────────────────────────
#  SKIN-TYPE → FINISH MAPPING  (Foundation / Concealer)
# ─────────────────────────────────────────────────────────────────────────────

SKIN_TYPE_FINISH_MAP = {
    "oily":        ["matte"],
    "dry":         ["dewy"],
    "combination": ["matte", "dewy"],
    "normal":      ["matte", "dewy"],
}


def get_allowed_finishes(skin_type):

    return SKIN_TYPE_FINISH_MAP.get((skin_type or "").strip().lower(), ["matte", "dewy"])

def get_brightening_offset(base_l_star):
    if base_l_star < 45:
        offset = 5.0       # Deep skin
    elif base_l_star < 62:
        offset = 6.5       # Medium skin
    else:
        offset = 8.0       # Light / fair skin

    # Never push the target beyond realistic product territory
    max_safe_offset = max(0.0, 92.0 - base_l_star)
    return min(offset, max_safe_offset)


# ─────────────────────────────────────────────────────────────────────────────
#  PRIMER: Skin-Type → Finish Mapping
# ─────────────────────────────────────────────────────────────────────────────

PRIMER_SKIN_TYPE_FINISH_MAP = {
    "oily":        ["matte", "mattifying", "pore-minimizing", "oil-control"],
    "dry":         ["hydrating", "dewy", "moisturizing", "illuminating"],
    "combination": ["matte", "hydrating", "balancing", "natural"],
    "normal":      ["matte", "dewy", "hydrating", "natural", "illuminating"],
}

# ─────────────────────────────────────────────────────────────────────────────
#  PRIMER: Ingredient Scoring Dictionaries
# ─────────────────────────────────────────────────────────────────────────────

KNOWN_IRRITANTS = {
    "alcohol", "denat alcohol", "fragrance", "parfum",
    "essential oil", "menthol", "witch hazel",
    "sodium lauryl sulfate", "sls",
}

BENEFICIAL_INGREDIENTS = {
    "oily":        {"niacinamide", "salicylic acid", "zinc", "kaolin", "silica"},
    "dry":         {"hyaluronic acid", "sodium hyaluronate", "glycerin", "squalane", "ceramide", "shea butter", "butyrospermum parkii", "tocopherol"},
    "combination": {"niacinamide", "hyaluronic acid", "sodium hyaluronate", "glycerin", "zinc"},
    "normal":      {"hyaluronic acid", "sodium hyaluronate", "glycerin", "tocopherol", "tocopheryl acetate", "aloe barbadensis", "aloe vera"},
}


# ─────────────────────────────────────────────────────────────────────────────
#  BLUSH: Undertone Harmony & Finish Mapping
# ─────────────────────────────────────────────────────────────────────────────

UNDERTONE_HARMONY = {
    "warm":    ["warm", "neutral"],
    "cool":    ["cool", "neutral"],
    "neutral": ["warm", "cool", "neutral"],
}

BLUSH_SKIN_TYPE_FINISH_MAP = {
    "oily":        ["matte", "natural"],
    "dry":         ["dewy", "radiant", "natural", "shimmer"],
    "combination": ["matte", "natural", "dewy","satin"],
    "normal":      ["matte", "dewy", "natural", "radiant", "shimmer","satin"],
}

# Blush lightness "pop zone" boundaries
BLUSH_L_OFFSET_MIN = -5     # Can be slightly darker than skin (e.g., berry on fair skin)
BLUSH_L_OFFSET_MAX = 25     # Can be lighter, but not wildly


# ─────────────────────────────────────────────────────────────────────────────
#  BLUSH: Pop Zone Score Helper
# ─────────────────────────────────────────────────────────────────────────────

def pop_zone_score(skin_L, blush_L, max_points=35.0):
    """
    Returns a score from 0–35 based on how well the blush L*
    sits in the ideal "pop zone" relative to skin L*.
    
    Sweet spot: blush is 8–18 L* units lighter than skin.
    Acceptable: within [-5, +25] range.
    Outside: 0 points.
    """
    diff = blush_L - skin_L
    
    sweet_min, sweet_max = 8.0, 18.0
    
    # Perfect — full score
    if sweet_min <= diff <= sweet_max:
        return max_points
    
    # Acceptable but below sweet spot
    if BLUSH_L_OFFSET_MIN <= diff < sweet_min:
        ratio = (diff - BLUSH_L_OFFSET_MIN) / (sweet_min - BLUSH_L_OFFSET_MIN)
        return round(max_points * (0.5 + 0.5 * ratio), 2)
    
    # Acceptable but above sweet spot
    if sweet_max < diff <= BLUSH_L_OFFSET_MAX:
        ratio = (BLUSH_L_OFFSET_MAX - diff) / (BLUSH_L_OFFSET_MAX - sweet_max)
        return round(max_points * (0.5 + 0.5 * ratio), 2)
    
    # Outside the acceptable range entirely
    return 0.0


# ─────────────────────────────────────────────────────────────────────────────
#  PRIMER RECOMMENDATION FUNCTION
# ─────────────────────────────────────────────────────────────────────────────

def recommend_primers(skin_profile, top_n=6, min_price=0, max_price=100000):
    from mybeautyapp.models import Product

    skin_type    = (skin_profile.skin_type or "").strip().lower()
    is_sensitive = bool(skin_profile.is_sensitive)
    allowed_finishes = PRIMER_SKIN_TYPE_FINISH_MAP.get(skin_type, ["matte", "dewy"])

    primers = Product.objects.filter(
        category__iexact='primer', 
        is_active=True,
        price__gte= min_price,
        price__lte= max_price
    )

    if not primers.exists():
        return []

    scored = []
    for product in primers:
        # ── HARD FILTER: finish ──
        pf = (product.finish or "").strip().lower()
        if pf and not any(af in pf for af in allowed_finishes):
            continue

        # ── BASE SCORE ──
        score = 70.0

        # ── INGREDIENT PARSING ──
        ingredients_text = (product.ingredients or "").lower()

        # ── SENSITIVITY PENALTY ──
        if is_sensitive:
            irritant_count = sum(1 for i in KNOWN_IRRITANTS if i in ingredients_text)
            score -= min(irritant_count * 15, 30)

        # ── BENEFICIAL INGREDIENT BONUS ──
        beneficials = BENEFICIAL_INGREDIENTS.get(skin_type, set())
        benefit_count = sum(1 for b in beneficials if b in ingredients_text)
        score += min(benefit_count * 8, 24)

        # ── FINAL CLAMP ──
        score = round(max(0.0, min(100.0, score)), 2)

        scored.append({
            'product':     product,
            'shade':       None,       # Primers have no shade
            'match_score': score,
        })

    scored.sort(key=lambda x: -x['match_score'])
    return scored[:top_n]


# ─────────────────────────────────────────────────────────────────────────────
#  BLUSH RECOMMENDATION FUNCTION
# ─────────────────────────────────────────────────────────────────────────────

def recommend_blushes(skin_profile, top_n=6, min_price=0, max_price=100000):
    from mybeautyapp.models import ProductShade

    # Guard: profile must have a colour reference
    if skin_profile.skin_color is None or not skin_profile.skin_color.hex_code:
        raise ValueError(
            "SkinProfile.skin_color must have a valid hex_code to run blush recommendations."
        )

    user_lab = hex_to_lab(skin_profile.skin_color.hex_code)
    user_L   = user_lab[0]

    user_undertone   = (skin_profile.undertone or "").strip().lower()
    skin_type        = (skin_profile.skin_type or "").strip().lower()
    is_sensitive     = bool(skin_profile.is_sensitive)

    compatible_undertones = UNDERTONE_HARMONY.get(user_undertone, ["warm", "cool", "neutral"])
    allowed_finishes      = BLUSH_SKIN_TYPE_FINISH_MAP.get(skin_type, ["matte", "dewy", "natural"])

    all_shades = (
        ProductShade.objects
        .select_related('product')
        .filter(product__category__iexact='blush', product__is_active=True, product__price__gte=min_price, product__price__lte=max_price)
    )

    if not all_shades.exists():
        return []

    scored = []
    for shade in all_shades:
        product = shade.product
        shade_undertone = (shade.suitable_undertone or "").strip().lower()

        # ── HARD FILTER: Undertone ──
        if shade_undertone not in compatible_undertones:
            continue

        # ── HARD FILTER: Sensitivity ──
        if is_sensitive and not shade.suitable_for_sensitive:
            continue

        # ── CIELAB conversion ──
        try:
            blush_lab = hex_to_lab(shade.shade_hex_code)
        except (ValueError, AttributeError):
            continue
        blush_L = blush_lab[0]

        # ── COMPONENT SCORES ──

        # 1. Undertone Match (40 pts max)
        if shade_undertone == user_undertone:
            ut_score = 40.0
        elif shade_undertone == "neutral":
            ut_score = 30.0
        else:
            ut_score = 20.0   # compatible but not exact match

        # 2. Pop Zone (35 pts max)
        pz_score = pop_zone_score(user_L, blush_L)

        # 3. Finish Bonus (15 pts max)
        pf = (product.finish or "").strip().lower()
        if pf and any(af in pf for af in allowed_finishes):
            finish_score = 15.0
        elif not pf:
            finish_score = 8.0
        else:
            finish_score = 0.0

        # 4. Sensitivity Bonus (10 pts max)
        if is_sensitive and shade.suitable_for_sensitive:
            sens_score = 10.0
        elif not is_sensitive:
            sens_score = 5.0   # non-sensitive users get a neutral baseline
        else:
            sens_score = 0.0

        total = round(min(100.0, max(0.0, ut_score + pz_score + finish_score + sens_score)), 2)

        scored.append({
            'product':     product,
            'shade':       shade,
            'match_score': total,
        })

    scored.sort(key=lambda x: -x['match_score'])
    return scored[:top_n]


# ─────────────────────────────────────────────────────────────────────────────
#  MAIN RECOMMENDATION DISPATCHER
# ─────────────────────────────────────────────────────────────────────────────

def recommend_products(skin_profile, category='foundation', concealer_goal='spot', min_price=0, max_price=100000, top_n=6):
    """
    Unified entry point — routes to the correct algorithm based on category.
    Returns a list of dicts: [{'product': Product, 'shade': ProductShade|None, 'match_score': float}]
    """
    category_lower = (category or 'foundation').strip().lower()

    # ── Primer: rule-based attribute matching (no shades) ──
    if category_lower == 'primer':
        return recommend_primers(skin_profile, top_n=top_n, min_price=min_price, max_price=max_price)

    # ── Blush: undertone-harmony + lightness pop zone ──
    if category_lower == 'blush':
        return recommend_blushes(skin_profile, top_n=top_n, min_price=min_price, max_price=max_price) 

    # ── Foundation / Concealer: existing CIELAB ΔE76 logic ──
    return _recommend_shade_match(skin_profile, category_lower, concealer_goal, top_n, min_price=min_price, max_price=max_price)



def _recommend_shade_match(skin_profile, category, concealer_goal, top_n, min_price=0, max_price=100000):
    from mybeautyapp.models import ProductShade

    # Guard: profile must have a colour reference
    if skin_profile.skin_color is None or not skin_profile.skin_color.hex_code:
        raise ValueError(
            "SkinProfile.skin_color must have a valid hex_code to run recommendations."
        )

    # Step 1: Convert user skin hex to Lab
    user_lab = hex_to_lab(skin_profile.skin_color.hex_code)
    #THE CONCEALER BRIGHTENING LOGIC 
    original_L = user_lab[0]  # Save BEFORE offset — needed for floor filter
    is_brightening = (category == 'concealer' and concealer_goal == 'brighten')

    if is_brightening:
        user_lab = user_lab.copy()
        user_lab[0] = user_lab[0] + get_brightening_offset(user_lab[0])

        
    skin_type    = (skin_profile.skin_type or "").strip().lower()
    is_sensitive = bool(skin_profile.is_sensitive)
    allowed_finishes = get_allowed_finishes(skin_type)

    # Step 2: Fetch all foundation shades in one DB query
    all_shades = (
        ProductShade.objects
        .select_related('product')
        .filter( product__category__iexact=category, 
            product__is_active=True,
            product__price__gte=min_price,
            product__price__lte=max_price)
    )

    if not all_shades.exists():
        return []

    # Steps 3–6: Filter, compute ΔE, score
    
    scored = []

    for shade in all_shades:
        product = shade.product

        # Hard filter — Finish must match skin type
        product_finish = (product.finish or "").strip().lower()
        if product_finish and product_finish not in allowed_finishes:
            continue

        # Convert shade hex to Lab (skip malformed hex codes)
        try:
            shade_lab = hex_to_lab(shade.shade_hex_code)
        except (ValueError, AttributeError):
            continue
         # Hard floor filter — when brightening, reject any shade that isn't
        # at least 2 L* units lighter than the user's ORIGINAL skin tone.
        # This physically prevents same-shade or darker results from appearing.
        if is_brightening and shade_lab[0] < original_L + 2.0:
            continue


        # ΔE76 perceptual color distance
        # When brightening, weight L* 2× heavier so lightness matters more
        # than undertone matching. Standard ΔE for everything else.
        if is_brightening:
            dL = user_lab[0] - shade_lab[0]
            da = user_lab[1] - shade_lab[1]
            db = user_lab[2] - shade_lab[2]
            de = float(np.sqrt((2.0 * dL) ** 2 + da ** 2 + db ** 2))
        else:
            de = delta_e_76(user_lab, shade_lab)
        match_score = delta_e_to_score(de)

        # Sensitivity bonus: small nudge so safe shades rank higher on ties
        if is_sensitive and shade.suitable_for_sensitive:
            match_score = min(100.0, round(match_score + 1.5, 2))

        scored.append({
            'product'     : product,
            'shade'       : shade,
            'match_score' : match_score,
            '_delta_e'    : de,       # internal — stripped before returning
        })

    if not scored:
        return []


    # Step 7: Sort by ΔE ascending -> return top N (strip internal field)
    scored.sort(key=lambda x: x['_delta_e'])

    return [
        {
            'product'     : item['product'],
            'shade'       : item['shade'],
            'match_score' : item['match_score'],
        }
        for item in scored[:top_n]
    ]
