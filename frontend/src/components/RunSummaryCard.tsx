import React from 'react';
import { GitBranch, AlertTriangle, CheckCircle, Clock, Shield } from 'lucide-react';

interface RunSummaryCardProps {
    data: any;
}

const RunSummaryCard: React.FC<RunSummaryCardProps> = ({ data }) => {
    if (!data) return null;

    return (
        <div className="glass-card p-6 mb-8 animate-fade-in-up">
            <div className="flex flex-col md:flex-row justify-between items-start md:items-center mb-6">
                <div>
                    <h2 className="text-xl font-bold text-white mb-1 flex items-center gap-2">
                        <Shield className="text-rift-success" /> Analysis Report
                    </h2>
                    <p className="text-gray-400 text-sm">{data.repository_url}</p>
                </div>
                <div className={`px-4 py-1 rounded-full text-sm font-bold border ${data.status === 'PASSED' ? 'bg-rift-success/20 border-rift-success text-rift-success' : 'bg-rift-error/20 border-rift-error text-rift-error'}`}>
                    {data.status}
                </div>
            </div>

            <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                <div className="bg-rift-dark p-4 rounded-lg border border-rift-border">
                    <div className="text-gray-400 text-xs uppercase mb-1 flex items-center gap-1"><GitBranch className="w-3 h-3" /> Branch Created</div>
                    <div className="font-mono text-sm text-rift-secondary truncate" title={data.branch_name}>
                        {data.branch_name}
                    </div>
                </div>

                <div className="bg-rift-dark p-4 rounded-lg border border-rift-border">
                    <div className="text-gray-400 text-xs uppercase mb-1 flex items-center gap-1"><AlertTriangle className="w-3 h-3 text-rift-warning" /> Failures Detected</div>
                    <div className="text-2xl font-bold text-white">{data.total_failures}</div>
                </div>

                <div className="bg-rift-dark p-4 rounded-lg border border-rift-border">
                    <div className="text-gray-400 text-xs uppercase mb-1 flex items-center gap-1"><CheckCircle className="w-3 h-3 text-rift-success" /> Fixes Applied</div>
                    <div className="text-2xl font-bold text-white">{data.total_fixes}</div>
                </div>

                <div className="bg-rift-dark p-4 rounded-lg border border-rift-border">
                    <div className="text-gray-400 text-xs uppercase mb-1 flex items-center gap-1"><Clock className="w-3 h-3" /> Duration</div>
                    <div className="text-xl font-bold text-white">{data.duration}</div>
                </div>
            </div>
        </div>
    );
};

export default RunSummaryCard;
