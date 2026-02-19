import React, { useState } from 'react';
import { Play, Loader2, Github, Users, User } from 'lucide-react';

interface InputSectionProps {
    onAnalyze: (data: any) => void;
    loading: boolean;
}

const InputSection: React.FC<InputSectionProps> = ({ onAnalyze, loading }) => {
    const [formData, setFormData] = useState({
        github_url: '',
        team_name: '',
        leader_name: ''
    });

    const handleSubmit = (e: React.FormEvent) => {
        e.preventDefault();
        if (formData.github_url && formData.team_name && formData.leader_name) {
            onAnalyze(formData);
        }
    };

    return (
        <div className="glass-card p-6 mb-8 transform transition-all hover:scale-[1.01]">
            <h2 className="text-2xl font-bold mb-6 gradient-text flex items-center gap-2">
                <Github className="w-6 h-6" /> Start Analysis
            </h2>
            <form onSubmit={handleSubmit} className="grid grid-cols-1 md:grid-cols-4 gap-4 items-end">
                <div className="md:col-span-2">
                    <label className="block text-sm font-medium text-gray-400 mb-1">GitHub Repository URL</label>
                    <div className="relative">
                        <input
                            type="text"
                            placeholder="https://github.com/username/repo"
                            className="w-full bg-rift-dark border border-rift-border rounded-lg px-4 py-3 pl-10 focus:ring-2 focus:ring-rift-primary outline-none transition-all"
                            value={formData.github_url}
                            onChange={(e) => setFormData({ ...formData, github_url: e.target.value })}
                            required
                        />
                        <Github className="absolute left-3 top-3.5 w-4 h-4 text-gray-500" />
                    </div>
                </div>

                <div>
                    <label className="block text-sm font-medium text-gray-400 mb-1">Team Name</label>
                    <div className="relative">
                        <input
                            type="text"
                            placeholder="Code Warriors"
                            className="w-full bg-rift-dark border border-rift-border rounded-lg px-4 py-3 pl-10 focus:ring-2 focus:ring-rift-primary outline-none transition-all"
                            value={formData.team_name}
                            onChange={(e) => setFormData({ ...formData, team_name: e.target.value })}
                            required
                        />
                        <Users className="absolute left-3 top-3.5 w-4 h-4 text-gray-500" />
                    </div>
                </div>

                <div>
                    <label className="block text-sm font-medium text-gray-400 mb-1">Team Leader</label>
                    <div className="relative">
                        <input
                            type="text"
                            placeholder="John Doe"
                            className="w-full bg-rift-dark border border-rift-border rounded-lg px-4 py-3 pl-10 focus:ring-2 focus:ring-rift-primary outline-none transition-all"
                            value={formData.leader_name}
                            onChange={(e) => setFormData({ ...formData, leader_name: e.target.value })}
                            required
                        />
                        <User className="absolute left-3 top-3.5 w-4 h-4 text-gray-500" />
                    </div>
                </div>

                <button
                    type="submit"
                    disabled={loading}
                    className="md:col-span-4 mt-4 w-full bg-gradient-to-r from-rift-primary to-rift-secondary hover:opacity-90 disabled:opacity-50 text-white font-bold py-3 px-6 rounded-lg flex items-center justify-center gap-2 transition-all shadow-lg shadow-rift-primary/20"
                >
                    {loading ? (
                        <><Loader2 className="animate-spin" /> Analyzing Repository...</>
                    ) : (
                        <><Play className="fill-current" /> Run Autonomous Agent</>
                    )}
                </button>
            </form>
        </div>
    );
};

export default InputSection;
