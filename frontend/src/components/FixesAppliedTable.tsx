import React from 'react';
import { FileCode, Check, X } from 'lucide-react';

interface Fix {
    file: string;
    bug_type: string;
    line_number: number;
    commit_message: string;
    status: string;
}

interface FixesAppliedTableProps {
    fixes: Fix[];
}

const FixesAppliedTable: React.FC<FixesAppliedTableProps> = ({ fixes }) => {
    if (!fixes || fixes.length === 0) {
        return (
            <div className="glass-card p-6 flex flex-col items-center justify-center min-h-[200px] text-gray-500">
                No fixes applied yet. Run the agent to see results.
            </div>
        )
    }

    const getBadgeColor = (type: string) => {
        switch (type) {
            case 'LINTING': return 'bg-blue-500/20 text-blue-400 border-blue-500/50';
            case 'SYNTAX': return 'bg-red-500/20 text-red-400 border-red-500/50';
            case 'LOGIC': return 'bg-purple-500/20 text-purple-400 border-purple-500/50';
            default: return 'bg-gray-500/20 text-gray-400 border-gray-500/50';
        }
    }

    return (
        <div className="glass-card p-6 overflow-hidden">
            <h3 className="text-lg font-bold text-gray-300 mb-4 flex items-center gap-2">
                <FileCode className="w-5 h-5" /> Applied Fixes
            </h3>
            <div className="overflow-x-auto">
                <table className="w-full text-left border-collapse">
                    <thead>
                        <tr className="text-gray-400 text-sm border-b border-rift-border">
                            <th className="py-3 px-4">File</th>
                            <th className="py-3 px-4">Bug Type</th>
                            <th className="py-3 px-4">Line</th>
                            <th className="py-3 px-4">Commit Message</th>
                            <th className="py-3 px-4">Status</th>
                        </tr>
                    </thead>
                    <tbody className="text-sm">
                        {fixes.map((fix, idx) => (
                            <tr key={idx} className="border-b border-rift-border/50 hover:bg-white/5 transition-colors">
                                <td className="py-3 px-4 font-mono text-rift-secondary">{fix.file}</td>
                                <td className="py-3 px-4">
                                    <span className={`px-2 py-1 rounded-md text-xs font-bold border ${getBadgeColor(fix.bug_type)}`}>
                                        {fix.bug_type}
                                    </span>
                                </td>
                                <td className="py-3 px-4 text-gray-400">{fix.line_number}</td>
                                <td className="py-3 px-4 text-gray-300 truncate max-w-[200px]" title={fix.commit_message}>
                                    {fix.commit_message}
                                </td>
                                <td className="py-3 px-4">
                                    {fix.status.includes('Fixed') || fix.status.includes('✓') ? (
                                        <span className="flex items-center gap-1 text-rift-success"><Check className="w-4 h-4" /> Fixed</span>
                                    ) : (
                                        <span className="flex items-center gap-1 text-rift-error"><X className="w-4 h-4" /> Failed</span>
                                    )}
                                </td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            </div>
        </div>
    );
};

export default FixesAppliedTable;
