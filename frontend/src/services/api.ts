import axios from 'axios';

const API_Base_URL = 'http://localhost:8000/api';

export const api = {
    analyzeRepo: async (data: any) => {
        try {
            const response = await axios.post(`${API_Base_URL}/analyze`, data);
            return response.data;
        } catch (error) {
            console.error("API Error:", error);
            throw error;
        }
    },

    getTaskStatus: async (taskId: string) => {
        try {
            const response = await axios.get(`${API_Base_URL}/status/${taskId}`);
            return response.data;
        } catch (error) {
            console.error("Status Check Error:", error);
            throw error;
        }
    }
};
