import api from './api';

export const analysisService = {
  async chat(query, docIds, sessionId = null) {
    const res = await api.post('/api/analysis/chat', {
      query,
      doc_ids: docIds,
      session_id: sessionId,
    });
    return res.data;
  },

  async getSummary(docId) {
    const res = await api.get(`/api/analysis/${docId}/summary`);
    return res.data;
  },

  async listSessions() {
    const res = await api.get('/api/analysis/sessions');
    return res.data;
  },

  async getSession(sessionId) {
    const res = await api.get(`/api/analysis/sessions/${sessionId}`);
    return res.data;
  },

  async compareDocuments(docIds, aspects) {
    const res = await api.post('/api/comparison/compare', {
      doc_ids: docIds,
      aspects,
    });
    return res.data;
  },

  async compareOneAspect(docIds, aspect) {
    const res = await api.post('/api/comparison/compare-one', {
      doc_ids: docIds,
      aspect,
    });
    return res.data;
  },
};
