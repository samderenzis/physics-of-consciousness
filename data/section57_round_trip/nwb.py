import json,fsspec,h5py
A=json.load(open('a458.json'))
def urls():
    return {a['path'].split('/')[1].replace('_behavior+ecephys.nwb',''):[u for u in a['contentUrl'] if 's3' in u][0] for a in A}
def op(u,block=2**20):
    fs=fsspec.filesystem('https',client_kwargs={'trust_env':True})
    return h5py.File(fs.open(u,block_size=block,cache_type='readahead'),'r')
