#dashboard for blogspot

blog_views = [150 , 800 , 2500 , 600 , 1200 , 450, 3000]

totl_views = 0
trend_count = 0

for views in blog_views:
    totl_views += views
    if views >1000:
        print("Trending")
        trend_count += 1
    elif views >= 500:
        print("Average")
    else:
        print("Low Traffic")

print("Total views :",totl_views)
print("Trending Posts :",trend_count)                


