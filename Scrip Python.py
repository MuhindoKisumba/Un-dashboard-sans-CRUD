@app.route('/fruits')
def fruits():
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        SELECT id_fruit, nom, origine, prix_achat, prix_vente, unite
        FROM vente.fruit
        ORDER BY id_fruit
    """)

    fruits = cur.fetchall()

    cur.close()
    conn.close()

    return render_template('fruits.html', fruits=fruits)


@app.route('/ajouter_fruit', methods=['POST'])
def ajouter_fruit():
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO vente.fruit
        (nom, origine, prix_achat, prix_vente, unite)
        VALUES (%s,%s,%s,%s,%s)
    """, (
        request.form['nom'],
        request.form['origine'],
        request.form['prix_achat'],
        request.form['prix_vente'],
        request.form['unite']
    ))

    conn.commit()
    cur.close()
    conn.close()

    return redirect('/fruits')


@app.route('/supprimer_fruit/<int:id>')
def supprimer_fruit(id):
    conn = get_db()
    cur = conn.cursor()

    cur.execute("DELETE FROM vente.fruit WHERE id_fruit=%s", (id,))

    conn.commit()
    cur.close()
    conn.close()

    return redirect('/fruits')


@app.route('/modifier_fruit/<int:id>', methods=['GET','POST'])
def modifier_fruit(id):
    conn = get_db()
    cur = conn.cursor()

    if request.method == 'POST':
        cur.execute("""
            UPDATE vente.fruit
            SET nom=%s,
                origine=%s,
                prix_achat=%s,
                prix_vente=%s,
                unite=%s
            WHERE id_fruit=%s
        """, (
            request.form['nom'],
            request.form['origine'],
            request.form['prix_achat'],
            request.form['prix_vente'],
            request.form['unite'],
            id
        ))

        conn.commit()
        cur.close()
        conn.close()
        return redirect('/fruits')

    cur.execute("SELECT * FROM vente.fruit WHERE id_fruit=%s", (id,))
    fruit = cur.fetchone()

    cur.close()
    conn.close()

    return render_template('modifier_fruit.html', fruit=fruit)