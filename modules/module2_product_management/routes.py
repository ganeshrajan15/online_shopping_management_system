from flask import Blueprint, render_template, request, redirect, url_for, flash

from modules.module1_authentication import db
from modules.module2_product_management.models import Product


product = Blueprint('product', __name__)


# ADD NEW PRODUCT
@product.route('/add-product', methods=['GET', 'POST'])
def add_product():

    if request.method == 'POST':

        name = request.form.get('name')
        description = request.form.get('description')
        category = request.form.get('category')
        price = request.form.get('price')
        stock = request.form.get('stock')

        new_product = Product(
            name=name,
            description=description,
            category=category,
            price=float(price),
            stock=int(stock)
        )

        db.session.add(new_product)
        db.session.commit()

        flash('Product added successfully!')

        return redirect(url_for('product.add_product'))

    return render_template('products/add_product.html')


# VIEW AND SEARCH PRODUCTS
@product.route('/products')
def view_products():

    search = request.args.get('search', '').strip()

    if search:
        products = Product.query.filter(
            db.or_(
                Product.name.ilike(f'%{search}%'),
                Product.category.ilike(f'%{search}%')
            )
        ).all()
    else:
        products = Product.query.all()

    return render_template(
        'products/view_products.html',
        products=products,
        search=search
    )


# EDIT PRODUCT
@product.route('/edit-product/<int:product_id>', methods=['GET', 'POST'])
def edit_product(product_id):

    product_item = Product.query.get_or_404(product_id)

    if request.method == 'POST':

        product_item.name = request.form.get('name')
        product_item.description = request.form.get('description')
        product_item.category = request.form.get('category')
        product_item.price = float(request.form.get('price'))
        product_item.stock = int(request.form.get('stock'))

        db.session.commit()

        flash('Product updated successfully!')

        return redirect(url_for('product.view_products'))

    return render_template(
        'products/edit_product.html',
        product=product_item
    )


# DELETE PRODUCT
@product.route('/delete-product/<int:product_id>', methods=['POST'])
def delete_product(product_id):

    product_item = Product.query.get_or_404(product_id)

    db.session.delete(product_item)
    db.session.commit()

    flash('Product deleted successfully!')

    return redirect(url_for('product.view_products'))