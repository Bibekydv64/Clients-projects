from flask import Blueprint, render_template, redirect, request, url_for
from data.products_data import product

products_datas = product()


landing_bp = Blueprint('landing', __name__)
@landing_bp.route('/')
@landing_bp.route('/home')
def home():
    return render_template('home.html')


@landing_bp.route('/products')
def products():
    search_query = request.args.get('q', '').strip()
    selected_category = request.args.get('category', '').strip()
    categories = sorted({
        item['category'].strip()
        for item in products_datas
        if item['category'].strip()
    })

    filtered_products = [
        item for item in products_datas
        if (
            not search_query
            or search_query.casefold() in item['product_name'].casefold()
            or search_query.casefold() in item['category'].casefold()
        )
        and (
            not selected_category
            or item['category'].strip().casefold() == selected_category.casefold()
        )
    ]

    return render_template(
        'products.html',
        products_datas=filtered_products,
        categories=categories,
        search_query=search_query,
        selected_category=selected_category,
    )

@landing_bp.route('/about')
def about():
    # Flask adds the blueprint prefix and #about anchor to the home URL.
    return redirect(url_for('landing.home') + '#about')

@landing_bp.route('/contacts')
def contacts():
    # Flask adds the blueprint prefix and #about anchor to the home URL.
    return redirect(url_for('landing.home') + '#contacts')



