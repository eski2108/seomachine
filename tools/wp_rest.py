import os, re, requests
BASE='https://www.k1removals.com'
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
def session():
    s=requests.Session(); s.headers['User-Agent']=UA
    s.get(BASE+'/newlogin', timeout=60)
    s.cookies.set('wordpress_test_cookie','WP Cookie check',domain='www.k1removals.com')
    r=s.post(BASE+'/newlogin',data={'log':os.environ['WP_USER'],'pwd':os.environ['WP_PASS'],'wp-submit':'Log In','redirect_to':BASE+'/wp-admin/','testcookie':'1'},timeout=60)
    assert any(c.name.startswith('wordpress_logged_in') for c in s.cookies), 'login failed'
    n=s.get(BASE+'/wp-admin/admin-ajax.php?action=rest-nonce',timeout=60).text.strip()
    s.headers['X-WP-Nonce']=n
    return s
