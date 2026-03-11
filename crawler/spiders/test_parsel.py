from parsel import Selector

html = "<html><body><h1>Hello, world!</h1></body></html>"
selector = Selector(text=html)
text = selector.xpath("//h1/text()").get()
print(text)

