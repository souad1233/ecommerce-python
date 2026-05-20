import json
with open ("cart.json","r")as f:
   cart=json.load(f)
with open ("product.json","r")as f:
   product=json.load(f)
total = 0
while True:
    print("1-Pour le client")
    print("2-Pour les salariés")
    n=int(input("chois:"))
    if n==1:
        print("Bienvenue dans notre petite boutique")
        while True:
            print("1-si vous souhaitez consulter la liste des produis")
            print("2-si vous souhaitez ajouter la description du produit à votre panier")
            print("3-si vous souhaitez consulter la liste des votre panier")
            print("4-si vous souhaitez supprimer une produis à votre panier")
            print("5-pour terminez le processus d'achat")
            note=int(input("chois:"))
            if note==1:
                for products in product:
                    print(products)
            elif note==2:
                produit=input("le nom de produit qui tu veux: ")
                quantité=int(input("la quantité de se produit: "))
                trouve=False
                for p in product:
                   if p["produit"]==produit:
                    trouve=True
                    if p["stock"]>=quantité:
                      prix=p["prix"]
                      cart.append({"produit":produit,
                      "quantite":quantité,"prix":prix})
                      p["stock"]-=quantité
                      with open ("cart.json","w")as f:
                       json.dump(cart,f,indent=4)
                      with open("product.json","w")as f:
                       json.dump(product,f,indent=4)
                      print("vous avez ajouter dans votre panier")
                    else:
                      print("stock inuffisant")
                    if trouve==False:
                      print("produit introvable")  
            elif note==3:
              for carts in cart:
                  print(carts)
            elif note==4:
              produit=input("le nom de produit qui tu veux supprime: ")
              for item in cart:
                if item["produit"] == produit:
                  cart.remove(item)    
                  break
                with open("cart.json", "w") as f:
                  json.dump(cart, f, indent=4)
                  print("PRODUIT SUPPRIMÉ")
            elif note==5:
              total=0
              print("----facture------")
              for itm in cart:
                sous_total=itm["prix"]*itm["quantite"]
                total+=sous_total
                print(itm["produit"],"prix:" ,itm["prix"],itm["quantite"] ,"|sous total:",sous_total)
                print("total à paye:",total,"DH")
                print("commande validée")
                cart=[]
                with open("cart.json","w")as f:
                 json.dump(cart,f,indent=4)
            else:
              break
    elif n==2:
      while True:
        print("ecpace employe")
        print("1-afficher produits+stock")
        print("2-produits en rupture")
        print("3-Ajoutr stock a un produit")
        print("4-Ajouter de nouveaux produits")
        print("5-retour")
        choix=int(input("choix: "))
        if choix==1:
          print("---stock---")
          for p in product:
            print("produit",p["produit"],"|prix:",p["prix"],"|stock",p["stock"])
        elif choix==2:
          print("----produit en rupture----")
          for p in product:
            if p["stock"]==0:
              print(p["produit"],"===> stock rupture")
        elif choix==3:
          produit=input("nom produit")
          prix=float(input("prix uniter"))
          quantité=int(input("quantité ajouter"))
          trouve=False
          for p in product:
            if p["produit"].lower()==produit.lower():
              p["stock"]+=quantité
              trouve=True
              print("stock mis à jour",p["stock"])
          if trouve==False:
            print("produit introuvable")
            with open("product.json","w")as f :
             json.dump(product,f,indent=4)
        elif choix==4:
          produit=input("nom de Produit")
          prix=float(input("prix de produit"))
          stock=int(input("stock de produit"))
          product.append({"produit":produit,"prix":prix,"stock":stock})
          with open("product.json","w")as f:
            json.dump(product,f,indent=4)
            print("produit ajoute")
        else:
          break




