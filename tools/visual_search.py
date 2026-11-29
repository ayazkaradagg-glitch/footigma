"""Commons discovery only; verify each license and attribution manually."""
import json,sys,urllib.request,urllib.parse
q=urllib.parse.urlencode(dict(action='query',generator='search',gsrsearch=sys.argv[1],gsrnamespace=6,gsrlimit=15,prop='imageinfo',iiprop='url|extmetadata',format='json'))
r=urllib.request.Request('https://commons.wikimedia.org/w/api.php?'+q,headers={'User-Agent':'FootigmaResearch/1.1 (manual editorial review)'})
print(json.dumps(json.load(urllib.request.urlopen(r,timeout=30)),indent=2))
