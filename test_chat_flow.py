"""Test the complete chat flow to see what's failing."""
import asyncio
import sys
sys.path.insert(0, r'C:\Users\Ashok\OneDrive\Desktop\LEXI-CHAIN\BACKEND')

from app.services.embedder import embed_query, embed_texts

async def test_embeddings():
    print("🧪 Testing embedding generation...")
    
    try:
        # Test query embedding
        print("\n1. Testing query embedding...")
        query = "Does this contract auto-renew?"
        query_emb = await embed_query(query)
        print(f"   ✅ Query embedding: {len(query_emb)}-dim vector")
        
        # Test text embeddings
        print("\n2. Testing text embeddings (batch)...")
        texts = [
            "This contract will auto-renew monthly unless terminated.",
            "The renewal clause requires 30 days notice.",
        ]
        text_embs = await embed_texts(texts)
        print(f"   ✅ Text embeddings: {len(text_embs)} vectors, each {len(text_embs[0])}-dim")
        
        # Check dimension consistency
        if len(query_emb) != len(text_embs[0]):
            print(f"   ❌ DIMENSION MISMATCH: Query is {len(query_emb)}-dim but texts are {len(text_embs[0])}-dim")
        else:
            print(f"   ✅ Dimensions match: {len(query_emb)}-dim (consistent)")
        
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = asyncio.run(test_embeddings())
    sys.exit(0 if success else 1)
